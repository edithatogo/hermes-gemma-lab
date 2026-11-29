# Evidence and limits

Initial local source implementation passed the hub's 7 offline tests across
canonical helpers and both lab entrypoints on Python 3.12.14. Tests covered
synthetic split output/dedup/validation alias, argument/error exits, dry-run
paths, mock-only downloader roots and shell cwd/env/argv/exit behavior.

The workspace then became unavailable. This remote candidate was reconstructed
from the recorded patch and exact GitHub sources; byte equivalence with the
unavailable tested local worktree has not been established. Fresh committed-head
tests and standalone installed-wheel checks remain required. Native MLX and
external benchmark data were unavailable; no training/quality claim is made.

The independent security draft PR owns only offline-ai-security.yml; this change
does not edit that workflow. Source provenance lives in the pinned hub package.
No source licence is asserted, no assets are transferred, and no accepted
consumer gitlinks are promoted.
