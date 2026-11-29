"""Local JWT, serialization and SIGKILL/disk-loss tests; no real campaign writes."""
import asyncio
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa
from mcp.server.auth.middleware.auth_context import auth_context_var
from mcp.server.auth.middleware.bearer_auth import AuthenticatedUser
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import mcp_adapter as adapter
from worktree_guard import WorktreeGuard
import test_mcp_adapter as fixture
import test_shared_store as shared
from test_gateway import Base, INSPECT, HOLSTER, QA, ledger, script
import staging
ISSUER='https://genesis-test.auth0.com/'
RESOURCE='https://genesis.example.invalid/mcp'
CLIENTS={'chatgpt-client':'gpt-session','gemini-client':'gemini-session'}

class JWT(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
    def verifier(self, clients=CLIENTS):
        key=self.key.public_key()
        class Keys:
            def get_signing_key_from_jwt(self,token):return type('Key',(),{'key':key})()
        return adapter.JWTVerifier(ISSUER,RESOURCE,clients,fixture.SUBJECT,key_client=Keys())
    def token(self,**changes):
        claims=dict(iss=ISSUER,aud=RESOURCE,sub=fixture.SUBJECT,azp='chatgpt-client',iat=int(time.time()),exp=int(time.time())+300,scope='genesis:read genesis:gm')
        claims.update(changes)
        return jwt.encode(claims,self.key,algorithm='RS256',headers={'kid':'test-key'})
    def test_signature_owner_issuer_audience_times_scopes_and_client_binding(self):
        for client,provider in CLIENTS.items():
            out=asyncio.run(self.verifier().verify_token(self.token(azp=client)))
            self.assertEqual(out.claims['provider'],provider)
        for changes in ({'sub':'other-owner'},{'iss':'https://attacker.invalid/'},{'aud':'other-api'},{'exp':1},{'iat':int(time.time())+300},{'nbf':int(time.time())+300},{'azp':'unregistered-client'},{'scope':'genesis:gm'}):
            with self.subTest(changes=changes):self.assertIsNone(asyncio.run(self.verifier().verify_token(self.token(**changes))))
        bad=jwt.encode({'sub':fixture.SUBJECT},'owner-login-is-not-the-server-signing-key',algorithm='HS256')
        self.assertIsNone(asyncio.run(self.verifier().verify_token(bad)))
    def test_codex_opt_in_third_client_is_bound_and_does_not_impersonate_existing_providers(self):
        # The third provider is allowed ONLY when explicitly configured, and
        # can never reuse an existing Auth0 azp or become gpt-session.
        signing_key = self.key.public_key()
        class Keys:
            def get_signing_key_from_jwt(self, token):
                return type("Key", (), {"key": signing_key})()
        third = dict(CLIENTS, **{"codex-client": "codex-session"})
        optional = adapter.JWTVerifier(ISSUER, RESOURCE, third, fixture.SUBJECT, key_client=Keys())
        for client, expected in third.items():
            result = asyncio.run(optional.verify_token(self.token(azp=client)))
            self.assertEqual(result.claims["provider"], expected)
        self.assertIsNone(asyncio.run(self.verifier().verify_token(self.token(azp="codex-client"))))
        for invalid in (
            {"chatgpt-client":"gpt-session", "gemini-client":"gemini-session", "other":"gpt-session"},
            {"chatgpt-client":"gpt-session", "other":"codex-session"},
            {"chatgpt-client":"gpt-session", "gemini-client":"gemini-session", "other":"unknown-session"},
            {"chatgpt-client":"gpt-session", "gemini-client":"gemini-session", "other":"codex-session", "other2":"codex-session"},
            {"chatgpt-client":"gpt-session", "gemini-client":"gemini-session", "other":"codex-session", 42:"codex-session"},
        ):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                adapter.JWTVerifier(ISSUER, RESOURCE, invalid, fixture.SUBJECT, key_client=Keys())
        for claims in ({"azp":"not-registered"},{"scope":"genesis:gm"},{"aud":"wrong-audience"},
                       {"sub":"wrong-owner"},{"exp":1},{"iss":"https://wrong.invalid/"}):
            with self.subTest(claims=claims):
                self.assertIsNone(asyncio.run(optional.verify_token(self.token(**({"azp":"codex-client"} | claims)))))

    def test_opaque_authorization_code_never_accepted_before_or_after_restart(self):
        # One-time code exchange is owned by Auth0, not by this resource server.
        for _ in range(2):self.assertIsNone(asyncio.run(self.verifier().verify_token('previously-used-authorization-code')))
        self.assertIsNotNone(asyncio.run(self.verifier().verify_token(self.token())))
    def test_jwks_failure_closes_access_and_endpoint_is_fixed(self):
        v=self.verifier()
        with patch.object(v.keys,'get_signing_key_from_jwt',side_effect=jwt.PyJWKClientError('private upstream text')):self.assertIsNone(asyncio.run(v.verify_token(self.token())))
        with patch('mcp_adapter.jwt.PyJWKClient') as keys:
            adapter.JWTVerifier(ISSUER,RESOURCE,CLIENTS,fixture.SUBJECT)
            keys.assert_called_once_with(ISSUER+'.well-known/jwks.json',timeout=5)
        for url in ('http://host/mcp','https://user:secret@host/mcp','https://host/mcp?token=secret'):
            with self.assertRaises(ValueError):adapter.https_url(url)

class BoundSessions(Base):
    def setUp(self):
        super().setUp();self.tools=fixture.tools(self.gw)
        self.tools.app.gm_tokens['gemini-session']='test-server-gemini-token'
    def test_both_sessions_read_identical_public_revision_and_digest(self):
        action,_=self.act(HOLSTER,provider='gpt-session');outputs=[]
        for provider in ('gpt-session','gemini-session'):
            token=fixture.access();token.claims={'provider':provider}
            with patch('mcp_adapter.get_access_token',return_value=token):
                out=self.tools.read('refresh');self.assertEqual(out['connection_provider'],provider)
                self.assertNotIn('state',out['public']);cursor=out['public']['cursor']
                same=self.tools.read('refresh',known_revision=cursor['revision'],known_ledger_head=cursor['ledger_head'],known_public_sha256=cursor['public_sha256']);self.assertFalse(same['changed'])
                with self.assertRaises(adapter.Refused):self.tools.read('refresh',known_revision=cursor['revision']+1)
                with self.assertRaises(adapter.Refused):self.tools.read('refresh',known_revision=cursor['revision'],known_ledger_head='wrong-head')
                self.assertIn('state',self.tools.read('refresh',include_full_state=True)['public']);outputs.append(cursor)
        self.assertEqual(*outputs);self.assertEqual(self.gw.action_status(action['action_id'])['status'],'submitted')
    def test_codex_readonly_projection_does_not_claim_gpt_action_or_reveal_private_state(self):
        action,_=self.act(HOLSTER,provider="gpt-session")
        token=fixture.access(scopes=[adapter.READ])
        token.claims={"provider":"codex-session"}
        before=self.gw.recovery()
        with patch("mcp_adapter.get_access_token",return_value=token):
            result=self.tools.read("refresh")
            self.assertEqual(result["connection_provider"],"codex-session")
            self.assertTrue(result["read_only"])
            self.assertIn("INSUFFICIENT_SCOPE",result["gm_write_blockers"])
            self.assertIn("PROVIDER_NOT_CONFIGURED",result["gm_write_blockers"])
            self.assertFalse(result["recovery"]["lease"]["held"])
            with patch.object(self.tools.app,"gm",side_effect=AssertionError("read-only Codex reached GM operation")):
                blocked=adapter.result(lambda:self.tools.gm("claim","codex-run"))
                self.assertEqual(blocked.structuredContent["error"]["code"],"INSUFFICIENT_SCOPE")
        self.assertEqual(self.gw.recovery()["in_flight"],before["in_flight"])
        self.assertEqual(self.gw.action_status(action["action_id"])["status"],"submitted")

    def test_codex_with_gm_scope_cannot_claim_gpt_routed_action(self):
        action,_=self.act(HOLSTER,provider="gpt-session")
        self.tools.app.gm_tokens["codex-session"]="test-server-codex-token"
        token=fixture.access()
        token.claims={"provider":"codex-session"}
        with patch("mcp_adapter.get_access_token",return_value=token):
            out=self.tools.gm("claim","isolated-codex-run",model="gpt-session",session="gpt-session")
        self.assertEqual(out["http_status"],409)
        self.assertEqual(out["result"]["error"]["code"],"NOT_ROUTED_HERE")
        self.assertEqual(self.gw.action_status(action["action_id"])["status"],"submitted")
        self.assertFalse(self.gw.recovery()["lease"]["held"])

    def test_provider_is_bound_to_token_not_model_or_session(self):
        self.act(HOLSTER,provider='gemini-session')
        with patch('mcp_adapter.get_access_token',return_value=fixture.access()):
            out=self.tools.gm('claim','run',model='gemini-session',session='gemini-session')
            self.assertEqual(out['result']['error']['code'],'NOT_ROUTED_HERE')
        token=fixture.access();token.claims={'provider':'gemini-session'}
        with patch('mcp_adapter.get_access_token',return_value=token):self.assertEqual(self.tools.gm('claim','gemini-run',model='gpt-session',session='chatgpt')['http_status'],200)
        self.assertEqual(self.gw._lock()[1]['provider'],'gemini-session')

    def test_signed_read_scope_cannot_claim_but_signed_gm_scope_can(self):
        from starlette.testclient import TestClient

        self.act(HOLSTER, provider="gpt-session")
        signer = JWT()
        signer.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        server = adapter.create_server(self.tools, signer.verifier(), ISSUER, RESOURCE)
        with TestClient(server.streamable_http_app(), base_url=RESOURCE.rsplit("/", 1)[0]) as client:
            headers = {"accept": "application/json, text/event-stream",
                       "mcp-protocol-version": "2025-11-25"}
            claim = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                     "params": {"name": "genesis_claim",
                                "arguments": {"run": "signed-run", "model": "fixture", "session": "fixture"}}}
            headers["authorization"] = "Bearer " + signer.token(scope="genesis:read")
            denied = client.post("/mcp", headers=headers, json=claim).json()["result"]
            self.assertTrue(denied["isError"])
            self.assertEqual(denied["structuredContent"]["error"]["code"], "INSUFFICIENT_SCOPE")
            self.assertFalse(self.gw.recovery()["lease"]["held"])
            headers["authorization"] = "Bearer " + signer.token()
            accepted = client.post("/mcp", headers=headers, json=claim).json()["result"]
            self.assertFalse(accepted.get("isError", False), accepted)
            self.assertEqual(self.gw.recovery()["lease"]["provider"], "gpt-session")

    def test_signed_codex_turn_resumes_with_one_accepted_roll(self):
        provider = "codex-session"
        action, _ = self.act(INSPECT, provider=provider)
        signer = JWT()
        signer.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        verifier = signer.verifier(dict(CLIENTS, **{"codex-client": provider}))
        token = asyncio.run(verifier.verify_token(signer.token(azp="codex-client")))
        self.assertEqual(token.claims["provider"], provider)

        with patch("mcp_adapter.get_access_token", return_value=token):
            blocked = adapter.result(lambda: self.tools.gm("claim", "codex-first"))
            self.assertEqual(blocked.structuredContent["error"]["code"], "PROVIDER_NOT_CONFIGURED")
            self.assertFalse(self.gw.recovery()["lease"]["held"])
            self.tools.app.gm_tokens[provider] = "fixture-only-codex-credential"
            self.assertTrue(self.tools.gm_scope_probe()["gm_write_ready"])

            def gm(verb, run, body=None):
                result = self.tools.gm(verb, run, body)
                self.assertEqual(result["http_status"], 200, result)
                return result["result"]

            first, resumed = "codex-first", "codex-resumed"
            scripted = script(provider)
            gm("claim", first)
            table_move = scripted.step(gm("context", first))
            gm("tables", first, table_move["tables"])
            roll_move = scripted.step(gm("context", first))
            self.assertEqual(len(roll_move["rolls"]), 1)
            request = roll_move["rolls"][0]
            receipt = gm("roll", first, request)["result"]
            gm("release", first)
            self.assertFalse(self.gw.recovery()["lease"]["held"])

            gm("claim", resumed)
            self.assertEqual(gm("roll", resumed, request)["result"], receipt)
            commit = scripted.step(gm("context", resumed))
            result = gm("commit", resumed, commit["proposal"])
            self.assertEqual(result["status"], "committed")
            self.assertEqual(result["publication"]["status"], "published")
            self.assertFalse(self.gw.recovery()["lease"]["held"])
            self.assertEqual(self.tools.read("refresh")["connection_provider"], provider)
        rolls = ledger.read_jsonl(self.gw.campaign / "records/roll_log.jsonl")
        self.assertEqual(sum(action["action_id"] in row["purpose"] for row in rolls), 1)

    def test_real_tcp_mcp_refresh_from_two_distinct_oauth_clients(self):
        import httpx,threading,uvicorn
        signer=JWT();signer.key=rsa.generate_private_key(public_exponent=65537,key_size=2048)
        self.tools.writes=False
        server=adapter.create_server(self.tools,signer.verifier(),ISSUER,RESOURCE)
        live=uvicorn.Server(uvicorn.Config(server.streamable_http_app(),host='127.0.0.1',port=0,log_level='error',access_log=False))
        thread=threading.Thread(target=live.run,daemon=True);thread.start()
        try:
            deadline=time.monotonic()+5
            while not live.started and thread.is_alive() and time.monotonic()<deadline:time.sleep(.01)
            self.assertTrue(live.started)
            port=live.servers[0].sockets[0].getsockname()[1]
            headers={'accept':'application/json, text/event-stream','mcp-protocol-version':'2025-11-25'}
            cursors=[]
            with httpx.Client(base_url=f'http://127.0.0.1:{port}',trust_env=False) as client:
                for client_id,provider in CLIENTS.items():
                    headers['authorization']='Bearer '+signer.token(azp=client_id)
                    headers['origin']='https://chatgpt.com' if provider=='gpt-session' else 'https://gemini.google.com'
                    init={'jsonrpc':'2.0','id':1,'method':'initialize','params':{'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':client_id,'version':'test'}}}
                    self.assertEqual(client.post('/mcp',headers=headers,json=init).status_code,200)
                    listing=client.post('/mcp',headers=headers,json={'jsonrpc':'2.0','id':2,'method':'tools/list','params':{}}).json()['result']['tools']
                    self.assertTrue(all(t['annotations']['readOnlyHint'] for t in listing))
                    self.assertNotIn('genesis_context',{t['name'] for t in listing})
                    response=client.post('/mcp',headers=headers,json={'jsonrpc':'2.0','id':3,'method':'tools/call','params':{'name':'genesis_refresh','arguments':{}}})
                    self.assertEqual(response.status_code,200)
                    out=response.json()['result']['structuredContent']
                    self.assertEqual(out['connection_provider'],provider);cursors.append(out['public']['cursor'])
                    for private in ('CANARY','recent_private','test-server-gemini-token'):self.assertNotIn(private,response.text)
            self.assertEqual(*cursors)
        finally:live.should_exit=True;thread.join(timeout=5)

class Serialization(unittest.TestCase):
    def test_two_processes_serialize_and_killed_holder_releases_kernel_lock(self):
        QA.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=QA) as temp:
            path=Path(temp)/'operation.lock';log=Path(temp)/'order.jsonl'
            source="""import json,sys,time
from worktree_guard import WorktreeGuard
with WorktreeGuard(sys.argv[1]):
 with open(sys.argv[2],'a') as f:f.write(json.dumps([sys.argv[3],'enter'])+'\\n');f.flush()
 time.sleep(0.15)
 with open(sys.argv[2],'a') as f:f.write(json.dumps([sys.argv[3],'exit'])+'\\n')
"""
            env=dict(__import__('os').environ,PYTHONPATH=str(HERE))
            workers=[subprocess.Popen([sys.executable,'-c',source,str(path),str(log),n],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE) for n in ('a','b')]
            for worker in workers:worker.communicate(timeout=10);self.assertEqual(worker.returncode,0)
            rows=[json.loads(line) for line in log.read_text().splitlines()]
            self.assertEqual([r[1] for r in rows],['enter','exit','enter','exit']);self.assertEqual(rows[0][0],rows[1][0]);self.assertEqual(rows[2][0],rows[3][0])
            holder=subprocess.Popen([sys.executable,'-u','-c',"import sys,time;from worktree_guard import WorktreeGuard\nwith WorktreeGuard(sys.argv[1]):\n print('held',flush=True);time.sleep(10)",str(path)],env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
            try:self.assertEqual(holder.stdout.readline().strip(),'held')
            finally:holder.kill();holder.communicate(timeout=5)
            with WorktreeGuard(path):pass
    def test_generation_survives_restart_but_disk_loss_requires_reapproval(self):
        with tempfile.TemporaryDirectory(dir=QA) as temp:
            path=Path(temp)/'operation.lock';first=WorktreeGuard(path)
            self.assertFalse(WorktreeGuard(path,first.generation).recovery_required)
            path.with_suffix('.generation.json').unlink();lost=WorktreeGuard(path,first.generation)
            self.assertTrue(lost.recovery_required);self.assertNotEqual(lost.generation,first.generation)

CHILD=r'''
import json,os,signal,subprocess,sys
from pathlib import Path
import staging
from service import App
from mcp_adapter import GatewayTools, for_gateway
from mcp.server.auth.middleware.auth_context import auth_context_var
from mcp.server.auth.middleware.bearer_auth import AuthenticatedUser
from test_mcp_adapter import access,SUBJECT
from test_gateway import script
gw=staging.open_shared(sys.argv[1],min_sync_s=0)
guard=for_gateway(gw,for_gateway(gw).generation)
tool=GatewayTools(App({gw.id:gw},{},None,gm_tokens={'gpt-session':'test-only-server-token'}),gw.id,SUBJECT,writes=True,guard=guard)
auth_context_var.set(AuthenticatedUser(access()))
assert tool.gm('claim','recovery-run')['http_status']==200
ctx=tool.gm('context','recovery-run')['result'];move=script('gpt-session').step(ctx)
assert tool.gm('tables','recovery-run',move['tables'])['http_status']==200
ctx=tool.gm('context','recovery-run')['result'];request=script('gpt-session').step(ctx)['rolls'][0]
mode=sys.argv[2];observed=Path(sys.argv[3]);real=gw._save_op
def save(op):
 if op['rolls']:
  observed.write_text(json.dumps({'request':request,'result':next(iter(op['rolls'].values()))['result']}))
  if mode=='before-push':os.kill(os.getpid(),signal.SIGKILL)
  if mode=='lost-ack':
   run=gw.store._run
   def dropped(args,**kwargs):
    out=run(args,**kwargs)
    if len(args)>1 and args[1]=='push' and out.returncode==0:return subprocess.CompletedProcess(args,128,'','fatal: Connection reset by peer')
    return out
   gw.store._run=dropped
   try:real(op)
   finally:os.kill(os.getpid(),signal.SIGKILL)
 return real(op)
gw._save_op=save
tool.gm('roll','recovery-run',request)
os.kill(os.getpid(),signal.SIGKILL)
'''

class DiskRecovery(unittest.TestCase):
    setUp=shared.Shared.setUp
    tearDown=shared.Shared.tearDown
    clone=shared.Shared.clone
    session=shared.Shared.session

    def test_player_http_and_signed_gm_share_disposable_git_pilot(self):
        from starlette.testclient import TestClient
        from providers import SessionProvider
        from service import App

        campaign = adapter.DATAPAD_PILOT
        repo = self.clone("pilot")
        shared.git(repo, "remote", "remove", "origin")
        shared.git(repo, "branch", "-m", "staging/provider-shared")
        shared.git(self.root, "init", "--quiet", "--bare", "-b", "staging/provider-shared", "pilot-origin.git")
        shared.git(repo, "remote", "add", "origin", str(self.root / "pilot-origin.git"))
        shared.git(repo, "push", "--quiet", "origin", "HEAD")
        scope = repo / "staging" / campaign
        initialized = staging.make_shared(scope, campaign)
        generation = adapter.for_gateway(initialized).generation
        player_token = "fixture-datapad-token-distinct-from-gm"
        gm_tokens = {"gpt-session": "fixture-gpt", "gemini-session": "fixture-gemini"}
        providers = {name: SessionProvider(name) for name in gm_tokens}
        signer = JWT()
        signer.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        verifier = signer.verifier()
        env = {
            "GENESIS_MCP_ISSUER": ISSUER, "GENESIS_MCP_RESOURCE": RESOURCE,
            "GENESIS_MCP_CLIENT_PROVIDERS": json.dumps(CLIENTS), "GENESIS_MCP_SUBJECT": fixture.SUBJECT,
            "GENESIS_MCP_ENABLE_WRITES": "1", "GENESIS_GM_TOKENS": json.dumps(gm_tokens),
            "GENESIS_STORAGE_GENERATION": generation, "GENESIS_DATAPAD_PILOT_PLAYER_TOKEN": player_token,
        }
        with patch.object(adapter, "JWTVerifier", return_value=verifier), patch.object(adapter, "create_server", wraps=adapter.create_server) as create:
            server = adapter.build(scope, env)
            tools = create.call_args.args[0]
        guard, pilot = tools.guard, tools.app.gateways[campaign]
        with self.assertRaisesRegex(ValueError, "dedicated Datapad pilot"):
            other_app = App({self.player.id: self.player}, providers, player_token, gm_tokens=gm_tokens)
            other_tools = adapter.GatewayTools(other_app, self.player.id, fixture.SUBJECT, local_reads=True)
            adapter.create_server(other_tools, signer.verifier(), ISSUER, RESOURCE)

        player = {"x-genesis-player-token": player_token}
        root = f"/v1/campaigns/{campaign}"
        steps = [
            {"id": "check", "type": "action", "option": "inspect_remote", "target": "remote"},
            {"id": "custom", "type": "free", "kind": "custom", "text": "Quietly note that inspection in my log."},
        ]
        action = staging.declare(pilot, "datapad-acceptance-0001", text="Inspect the remote and quietly note that inspection in my log.",
                                 steps=steps, provider="gpt-session")
        with TestClient(server.streamable_http_app(), base_url=RESOURCE.rsplit("/", 1)[0]) as client:
            def call(name, provider="chatgpt-client", **arguments):
                headers = {"accept": "application/json, text/event-stream", "mcp-protocol-version": "2025-11-25",
                           "authorization": "Bearer " + signer.token(azp=provider)}
                reply = client.post("/mcp", headers=headers, json={"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                                     "params": {"name": name, "arguments": arguments}})
                self.assertEqual(reply.status_code, 200, reply.text)
                return reply.json()["result"]["structuredContent"]

            self.assertEqual(client.get(root + "/state").status_code, 401)
            self.assertEqual(client.get(root + "/state", headers={"x-genesis-player-token": gm_tokens["gpt-session"]}).status_code, 401)
            self.assertEqual(client.get("/v1/campaigns/shared-1/state", headers=player).status_code, 404)
            self.assertEqual(client.post("/mcp", headers=player).status_code, 401)
            self.assertEqual(client.post(root + "/provider", headers=player, json={}).status_code, 404)
            opening = client.get(root + "/state", headers=player).json()
            start = opening["cursor"]
            manifest = opening["capability_manifest"]
            self.assertEqual(manifest["schema"], "genesis-capability-manifest/0.1")
            self.assertEqual(manifest["version"], "1")
            self.assertEqual(manifest["generated_from"]["context_id"], start["context_id"])
            self.assertEqual(manifest["authored_by"], "server")
            self.assertIn("inspect_remote", manifest["supported"]["options"])
            self.assertFalse(manifest["limited"])
            self.assertRegex(manifest["digest"], r"^[0-9a-f]{8}$")
            preflight_path = root + "/actions/preflight"
            self.assertEqual(client.post(preflight_path, json=action).status_code, 401)
            checked = client.post(preflight_path, headers=player, json=action)
            self.assertEqual(checked.status_code, 200, checked.text)
            self.assertEqual(checked.json()["cursor"], start)
            self.assertTrue(checked.json()["preflight"]["submittable"])
            stale = {**action, "context_id": "old-scene"}
            self.assertEqual(client.post(preflight_path, headers=player, json=stale).status_code, 409)
            self.assertIsNone(pilot.recovery()["in_flight"])
            self.assertEqual(client.get(root + "/state", headers=player).json()["cursor"], start)
            guard.expected_generation = "invalid-generation"
            self.assertEqual(client.post(root + "/actions", headers=player, json=action).status_code, 503)
            self.assertIsNone(pilot.recovery()["in_flight"])
            guard.expected_generation = guard.generation
            self.assertEqual(client.post(root + "/actions", headers=player, json={**action, "gm_provider": []}).status_code, 422)
            self.assertEqual(client.post(root + "/actions", headers=player, json=action).status_code, 202)
            self.assertTrue(client.post(root + "/actions", headers=player, json=action).json()["duplicate"])
            self.assertEqual(call("genesis_claim", provider="gemini-client", run="wrong-provider", model="fixture", session="test")
                             ["result"]["error"]["code"], "NOT_ROUTED_HERE")
            run = "datapad-pilot-run"
            call("genesis_claim", run=run, model="signed-test-fixture", session="test")
            context = call("genesis_context", run=run)["result"]
            self.assertEqual(context["declaration"]["steps"], action["declaration"]["steps"])
            self.assertEqual(context["declaration"]["steps"][1]["text"], steps[1]["text"])
            scripted = script("gpt-session")
            call("genesis_tables", run=run, body=scripted.step(context)["tables"])
            current = call("genesis_context", run=run)["result"]
            roll_request, = scripted.step(current)["rolls"]
            roll = call("genesis_roll", run=run, body=roll_request)["result"]["result"]
            self.assertEqual(call("genesis_roll", run=run, body=roll_request)["result"]["result"], roll)
            proposal = scripted.step(call("genesis_context", run=run)["result"])["proposal"]
            proposal["events"].append({"kind": "observation", "actor": "aero", "visibility": "player",
                                       "summary": "Aero quietly notes the inspection in his log.",
                                       "details": {"step_id": "custom"}})
            bare_event = {"kind": "reservation_reconciled", "details": {"charged": {"action": 1}}}
            refusal = call("genesis_commit", run=run, body={**proposal, "events": [*proposal["events"], bare_event]})
            self.assertTrue(any(problem["code"] == "RESERVED_KIND"
                                for problem in refusal["result"]["error"]["problems"]), refusal)
            unknown = [{"step_id": "undeclared", "substeps": [{"status": "completed", "text": "Invented"}]}]
            refusal = call("genesis_commit", run=run, body={**proposal, "substeps": unknown})
            self.assertEqual(refusal["result"]["error"]["code"], "BAD_SUBSTEPS")
            proposal["substeps"] = [
                {"step_id": "check", "substeps": [{"status": "completed", "text": "Inspect the remote"}]},
                {"step_id": "custom", "substeps": [{"status": "completed", "text": steps[1]["text"]}]},
            ]
            committed = call("genesis_commit", run=run, body=proposal)
            self.assertEqual(committed["result"]["publication"]["status"], "published", committed)
            state = client.get(root + "/state", headers=player).json()
            self.assertGreater(state["cursor"]["revision"], start["revision"])
            self.assertNotIn("CANARY", json.dumps(state))
            self.assertEqual(state["capability_manifest"]["generated_from"]["context_id"], state["cursor"]["context_id"])
            outcomes = state["state"]["contest_declaration"]["substeps"]
            self.assertEqual([item["step_id"] for item in outcomes], ["check", "custom"])
            self.assertEqual(outcomes[1]["text"], steps[1]["text"])
            self.assertTrue(all(item["event_id"].startswith("evt_") for item in outcomes))
            self.assertTrue(client.post(root + "/actions", headers=player, json=action).json()["duplicate"])
            self.assertEqual(client.get(root + "/state", headers=player).json()["cursor"], state["cursor"])
            status_path = f"{root}/actions/{action['action_id']}"
            self.assertEqual(client.get(status_path, headers=player).json()["status"], "committed")
            gemini = call("genesis_refresh", provider="gemini-client")
            self.assertEqual(gemini["connection_provider"], "gemini-session")
            self.assertEqual({k: gemini["public"]["cursor"][k] for k in state["cursor"]}, state["cursor"])
            self.assertFalse(gemini["recovery"]["lease"]["held"])
        rolls = ledger.read_jsonl(pilot.campaign / "records/roll_log.jsonl")
        self.assertEqual(sum(action["action_id"] in row["purpose"] for row in rolls), 1)

    def test_signed_codex_context_uses_external_git_authority(self):
        from starlette.testclient import TestClient
        from gateway import brief

        action = staging.declare(self.player, 'external-0001', text=INSPECT, provider='codex-session')
        self.player.submit(action)
        player_repo = self.player.store.repo
        for name in brief.RULE_FILES:
            path = player_repo / name
            path.write_bytes(path.read_bytes() + b'\n ')
        sheet = player_repo / brief.SHEET_FILE
        original_sheet = sheet.read_bytes()
        changed_sheet = original_sheet.replace(b'maximum_hp: 11', b'maximum_hp: 17', 1)
        self.assertNotEqual(changed_sheet, original_sheet)
        sheet.write_bytes(changed_sheet)
        shared.git(player_repo, 'add', '--', *brief.RULE_FILES, brief.SHEET_FILE)
        shared.git(player_repo, '-c', 'user.name=t', '-c', 'user.email=t@t.invalid',
                   'commit', '-qm', 'Pin different brief inputs in fixture authority')
        shared.git(player_repo, 'push', '-q', 'origin', 'staging')
        with tempfile.TemporaryDirectory(prefix='genesis-authority-', dir=brief.REPO.parent) as external:
            checkout = Path(external) / 'authority'
            shared.git(self.root, 'clone', '--quiet', str(self.root / 'origin.git'), str(checkout))
            gateway = staging.open_shared(checkout / 'staging/env', min_sync_s=0)
            self.assertFalse(gateway.campaign.is_relative_to(brief.REPO))
            tools = fixture.tools(gateway)
            tools.app.gm_tokens['codex-session'] = 'test-server-codex-token'
            signer = JWT()
            signer.key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
            verifier = signer.verifier({**CLIENTS, 'codex-client': 'codex-session'})
            server = adapter.create_server(tools, verifier, ISSUER, RESOURCE)
            headers = {'accept': 'application/json, text/event-stream', 'mcp-protocol-version': '2025-11-25',
                       'authorization': 'Bearer ' + signer.token(azp='codex-client')}
            run = 'external-run'

            with TestClient(server.streamable_http_app(), base_url=RESOURCE.rsplit('/', 1)[0]) as client:
                def call(name, *, error=None, **arguments):
                    response = client.post('/mcp', headers=headers, json={'jsonrpc': '2.0', 'id': 1,
                                           'method': 'tools/call', 'params': {'name': name, 'arguments': arguments}})
                    self.assertEqual(response.status_code, 200)
                    result = response.json()['result']
                    if error:
                        self.assertTrue(result.get('isError'))
                        payload = result['structuredContent']
                        self.assertEqual(payload.get('result', payload)['error']['code'], error)
                        return
                    self.assertFalse(result.get('isError'), result['structuredContent'])
                    return result['structuredContent']['result']

                call('genesis_claim', run=run, model='fixture', session='external-authority-test')
                authority_head = shared.git(checkout, 'rev-parse', '--short', 'HEAD').strip()
                context = call('genesis_context', run=run)
                self.assertEqual(context['provider'], 'codex-session')
                self.assertEqual(context['action']['action_id'], action['action_id'])
                self.assertEqual(context['ledger_head'], action['ledger_head'])
                meta = context['brief']['meta']
                inputs = meta['brief_inputs']
                self.assertEqual(inputs['schema'], 'genesis-brief-inputs/1')
                self.assertEqual(inputs['source'], 'campaign-authority-git')
                self.assertEqual(len(inputs['authority_commit']), 40)
                shared.git(checkout, 'merge-base', '--is-ancestor', authority_head, inputs['authority_commit'])
                paths = (*brief.RULE_FILES, brief.SHEET_FILE)
                hashes = {name: hashlib.sha256((checkout / name).read_bytes()).hexdigest() for name in paths}
                self.assertEqual(inputs['sha256'], hashes)
                expected_version = hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
                self.assertEqual(inputs['version'], 'sha256:' + expected_version)
                for name in paths:
                    self.assertNotEqual(hashes[name], hashlib.sha256((brief.REPO / name).read_bytes()).hexdigest())
                for name in brief.RULE_FILES:
                    self.assertEqual(meta['ruleset'][Path(name).name], hashes[name][:16])
                self.assertEqual(context['brief']['fields']['aero.hp']['value'][1], 17)
                git_meta = meta['git']
                self.assertTrue(inputs['authority_commit'].startswith(git_meta['commit']))
                self.assertEqual(git_meta['branch'], 'staging')
                self.assertTrue(git_meta['ledger_files_committed'])
                self.assertEqual(git_meta['ahead_of_upstream'], '0')
                # Context can persist lease progress. The cited commit must be on the authority history.
                shared.git(checkout, 'merge-base', '--is-ancestor', authority_head, git_meta['commit'])
                shared.git(checkout, 'merge-base', '--is-ancestor', git_meta['commit'], 'HEAD')
                hidden = gateway.campaign / 'hidden/GM_LEDGER.md'
                self.assertEqual(meta['ruleset']['GM_LEDGER.md'], hashlib.sha256(hidden.read_bytes()).hexdigest()[:16])
                self.assertEqual(context['operation']['rolls'], {})
                self.assertIsNone(context['operation']['tables'])
                authority_rule = checkout / brief.RULE_FILES[0]
                committed_bytes = authority_rule.read_bytes()
                try:
                    authority_rule.write_bytes(committed_bytes + b'uncommitted')
                    call('genesis_context', run=run, error='BRIEF_INPUTS_INVALID')
                    authority_rule.unlink()
                    call('genesis_context', run=run, error='BRIEF_INPUTS_INVALID')
                finally:
                    authority_rule.write_bytes(committed_bytes)

                scripted = script('codex-session')
                call('genesis_tables', run=run, body=scripted.step(context)['tables'])
                context = call('genesis_context', run=run)
                request, = scripted.step(context)['rolls']
                first_roll = call('genesis_roll', run=run, body=request)
                call('genesis_release', run=run)
                run = 'external-resume'
                call('genesis_claim', run=run, model='fixture', session='external-authority-test')
                replay = call('genesis_roll', run=run, body=request)
                self.assertTrue(replay['replayed'])
                self.assertEqual(first_roll['result'], replay['result'])
                context = call('genesis_context', run=run)
                accepted = call('genesis_commit', run=run, body=scripted.step(context)['proposal'])
                self.assertEqual(accepted['status'], 'committed')
                self.assertEqual(accepted['publication']['status'], 'published')
                with gateway.store.local_snapshot():
                    recovery = gateway.recovery()
                    self.assertIsNone(recovery['in_flight'])
                    self.assertFalse(recovery['lease']['held'])
                    self.assertGreater(recovery['revision'], context['revision'])
                    rolls = ledger.read_jsonl(gateway.campaign / 'records/roll_log.jsonl')
                    self.assertEqual(sum(action['action_id'] in row['purpose'] for row in rolls), 1)
                    self.assertFalse(ledger.validate_all(gateway.campaign)[1])

    def scenario(self,phase,lose_disk):
        action=staging.declare(self.player,'recovery-0001',text=INSPECT,provider='gpt-session');self.player.submit(action)
        root=self.clone('server');scope=root/'staging/env';observed=self.root/'observed.json'
        env=dict(__import__('os').environ,PYTHONPATH=str(HERE),PYTHONDONTWRITEBYTECODE='1')
        child=subprocess.run([sys.executable,'-c',CHILD,str(scope),phase,str(observed)],env=env,capture_output=True,text=True,timeout=30)
        self.assertEqual(child.returncode,-9,'Child must stop abruptly at the requested boundary')
        expected=json.loads(observed.read_text())
        if lose_disk:shutil.rmtree(root);root=self.clone('restored');scope=root/'staging/env'
        gw=staging.open_shared(scope,min_sync_s=0);tool=fixture.tools(gw);token=auth_context_var.set(AuthenticatedUser(fixture.access()))
        try:
            result=tool.gm('roll','recovery-run',expected['request']);self.assertEqual(result['http_status'],200)
            self.assertEqual(result['result']['result'],expected['result'])
            if phase!='before-push':self.assertTrue(result['result']['replayed'])
            again=tool.gm('roll','recovery-run',expected['request']);self.assertTrue(again['result']['replayed'])
            self.assertEqual(result['result']['result'],again['result']['result'])
            rows=[r for r in ledger.read_jsonl(gw.campaign/'records/roll_log.jsonl') if action['action_id'] in r['purpose']];self.assertEqual(len(rows),1)
        finally:auth_context_var.reset(token)
    def test_process_restart_after_local_dice_write_before_push(self):self.scenario('before-push',False)
    def test_complete_disk_loss_before_unacknowledged_push(self):self.scenario('before-push',True)
    def test_complete_disk_loss_after_accepted_roll(self):self.scenario('accepted',True)
    def test_complete_disk_loss_after_server_accepts_but_ack_is_lost(self):self.scenario('lost-ack',True)

    def test_disk_loss_during_partial_batch_uses_remotely_accepted_plan(self):
        import gateway as module
        from runner import run_turn
        from test_gateway import script
        action=staging.declare(self.player,'batch-loss-0001',text=INSPECT,provider='gpt-session')
        self.player.submit(action);first=self.session('batch-server');real=module.batch.apply
        def torn(campaign,request,lock,run,led,after_stream=None):
            def crash(_):raise RuntimeError('test process interruption')
            return real(campaign,request,lock,run,led,after_stream=crash)
        with patch.object(module.batch,'apply',side_effect=torn):
            with self.assertRaises(RuntimeError):run_turn(first,script('gpt-session'),run='batch-run')
        accepted=first._op(action['action_id'])['commit']['fingerprint']
        shutil.rmtree(first.store.repo)
        recovered=self.session('batch-restored')
        out=run_turn(recovered,script('gpt-session',lambda *_:self.fail('Recovery cannot ask a GM to re-author')),run='batch-run')
        self.assertEqual((out['outcome'],out['authored']),('committed',False))
        self.assertEqual(recovered._op(action['action_id'])['commit']['fingerprint'],accepted)
        self.assertFalse(ledger.validate_all(recovered.campaign)[1])

    def test_render_boot_preserves_dirty_or_ahead_work_and_fresh_clone_recovers(self):
        spec=importlib.util.spec_from_file_location('render_boot',HERE/'deploy/start.py')
        boot=importlib.util.module_from_spec(spec);spec.loader.exec_module(boot)
        data=self.root/'render-disk';remote=str(self.root/'origin.git')
        def prepare():return boot.prepare(data,repository=remote,branch='staging',scope_relative='staging/env',campaign_id='shared-test')
        scope=prepare();repo=data/'authority';before=shared.git(repo,'rev-parse','HEAD')
        self.assertEqual(prepare(),scope);self.assertEqual(shared.git(repo,'rev-parse','HEAD'),before)
        file=repo/'unaccepted.txt';file.write_text('preserve local-only work')
        with self.assertRaises(ValueError):prepare()
        self.assertTrue(file.exists())
        shared.git(repo,'add','unaccepted.txt');shared.git(repo,'-c','user.name=test','-c','user.email=t@invalid','commit','--quiet','-m','unconfirmed')
        ahead=shared.git(repo,'rev-parse','HEAD')
        with self.assertRaises(ValueError):prepare()
        self.assertEqual(shared.git(repo,'rev-parse','HEAD'),ahead)

if __name__=='__main__':unittest.main()
