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

## Restored-runtime qualification

This exact consumer source `059e64501cad6a03ce80fc19bd16557da48f1130` and the other lab ran the
committed eight-case suite at hub source
`908316bcd467ecec59ae35a1cc974cdf1b50a7fb`: all eight passed on Python 3.12.14.
The clean source-only wheel SHA256 is
`2c22f3f6f5fd818e12098f5a855b752a53920e5765b76459fb50b8d6214b9d50`.
Its allowlist contains seven source/provenance files and four package metadata
files, with no data/model/benchmark assets or shell entrypoint.

The wheel and declared dependencies were explicitly installed in an isolated
venv. From a separate temporary cwd using Python -I and no PYTHONPATH, both labs
passed 17 checks in total: installed import location, actual split/dedup/alias
output and input errors, train dry-run/path/required-config behavior, comparison
dry-run, stub bakeoff output, and downloader help/invalid-profile exit. No data
download, model load or native operation ran. Independent exact-source review
found no remaining introduced blocker after the hub child-interpreter fix.

These results supersede the earlier outage-related execution gaps for this
source. This receipt changes documentation only. The tested source dependency
pin and accepted hub gitlinks are unchanged. Native training/evaluation, hosted
contract CI/release ownership and source-licence publication gates remain open.

The hub's Conductor consistency checker, run against this lab, reports three
pre-existing unchecked acceptance items in the completed qwen3-smoke_20260520
track: health-gap closeout, hub readiness receipt, and health >= 9.5. The same
three failures reproduce against the original main Conductor files. No new
track error is reported. Those other-owner records are unchanged; the existing
consistency failure remains an integration gate, not waived by this extraction.
