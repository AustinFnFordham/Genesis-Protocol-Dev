# Local ComfyUI qualification

**Qualified for UI-01 reference-conditioned graphite · 12 December 2026**

The selected instance used the installed Windows ComfyUI Desktop core `0.22.2`, Python `3.12.11`, existing E: environment Torch `2.8.0+cu129`, and the RTX 5090 with driver `621.47`. It ran on loopback using temporary input, output, user and database paths. External API nodes and custom nodes were disabled for this proof. The built-in optional GLSL import reported missing OpenGL dependencies. The qualified graph uses none of that feature set. Existing dependencies and model weights supplied the local run.

| Check | Outcome |
|---|---|
| Live API | `GET /system_stats` identified device and runtime. `GET /object_info` returned 517 registered classes. `POST /prompt` and `GET /history/{id}` completed locally. |
| Compatible loaders | The live registry advertised FLUX.2 Klein 4B, Qwen 3 4B and FLUX.2 VAE in their matching loader inputs. The graph executed with those weights. Model digests and node classes are in the [run record](proof/run-record.json). |
| Geometry conditioning | Same 640×384 seed `740151`, Euler, FLUX.2 scheduler, 4 steps, and text prompt for both versions. Only the conditioned version attaches the exact geometry guide through `ReferenceLatent`. |
| Reproduction | A second conditioned job used byte-identical guide pixels under a different filename. Its sampler and decode nodes executed, while loader and constant nodes were cached. The decoded RGB SHA-256 matched the first result exactly. File digests differ because the prompt metadata records the different file/prefix. |
| Output control | At luma threshold 24, guide bounds were [69, 53, 570, 333], conditioned result [69, 53, 570, 334], and unconditioned result [54, 40, 584, 340], in exclusive-max pixel coordinates. This measures the outer coupon approximation. The authored mask determines the final silhouette. |

[View the geometry guide](proof/references/geometry-guide.png) · [View the conditioned proof](proof/references/conditioned.png) · [View the unconditioned comparison](proof/references/unconditioned.png)

The project reuses the previous Equipment Forge local ReferenceLatent graph pattern. UI-01 uses a fixed masked surface coupon as the shared material source. The renderer harvests the central x=250–506, y=126–254 region, removes broad baked lighting, and uses its high-frequency detail only in the exposed authored graphite housing. This preserves one shared material identity and precise edges across both objects. Inspecting proof imagery at enlarged scale makes the texture easiest to compare. Intended strength is quiet at handset size.

## Re-run the graph

Launch a compatible existing ComfyUI instance with a temporary input directory and loopback API. From UI-01, run the following using the instance's input folder and port.

```powershell
python forge/graphite_proof.py --input-dir PATH_TO_INPUT --port 51887 --ledger PATH_TO_LEDGER.json
```

The runner stages the guide, checks registered node and loader choices, submits conditioned, repeat and unconditioned prompts, and writes the prompt IDs. ComfyUI can serve an identical repeat from its cache. To verify executed resampling, use a byte-identical reference under a new input filename and compare decoded pixel hashes after confirming the sampler and decoder executed via history. The committed [run record](proof/run-record.json) captures the reference, graph, model hashes, output evidence and repeat result.

The proof qualifies this exact built-in node/model path. Other checkpoints, optional extensions, and larger batch use need explicit qualification. Model redistribution and licensing review remain prerequisites for a promoted production pack.
