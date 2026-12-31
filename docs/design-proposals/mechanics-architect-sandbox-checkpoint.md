# Mechanics Architect sandbox checkpoint

This branch is a noncanonical backup lane, not a release or a deployment branch. Do not merge sandbox output into a campaign or canonical data branch without a separate review.

- Initial source: `2a1e324abc81f94e3550851d9d6eb7326c74b0ee`.
- Initial fixture: `development/gm_provider/npc_review.py` and `development/gm_provider/test_npc_review.py` from that exact commit. No campaign records or GitHub credentials are exposed to the shell.
- Reproduction: from the scratch repository root, run `PYTHONDONTWRITEBYTECODE=1 python3 development/gm_provider/test_npc_review.py`. The first isolated run printed `ok npc review tests`.
- The shell can make local scratch commits. Those commits do not push themselves. For off-machine backup, review the patch against the source commit, exclude secrets, personal data and protected Genesis paths, and write only the approved changes to this sandbox branch using the separate GitHub connection. Keep the source commit and test result with each checkpoint.
