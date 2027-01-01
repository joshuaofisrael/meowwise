# Legal holds (reversible) — MeowWise / meowwise.com

Holds for the 2027-01 legal-risk remediation sprint. Flip the flags in `_build.py` (and regenerate the toxic checker with `_tools/gen_toxic.py` when changing the toxic hold) to restore prior behavior. Do not delete this folder or the suspended presentation logic.

## Flags (in `_build.py`)

| Flag | Default on this branch | Effect |
|---|---|---|
| `LEGAL_HOLD_TOXIC_SAFE_VERDICTS` | `True` | Suspends "Non toxic" / safe checker verdicts. Unknown, unlisted, or concerning ingestion fails closed to vet / poison-control referral. Lilies remain Emergency. |
| `LEGAL_HOLD_NONESSENTIAL_TRACKING` | `True` | Disables GA4 script load, Cloudflare Web Analytics beacon injection, AdSense/personalized ads, and Google Fonts third-party requests sitewide. Keeps `GA4_ID`, `CF_BEACON_TOKEN`, and `ads.txt` values in the repo for later re-enable after COPPA classification and counsel review. |

## Why

- Harm prevention: overconfident non-toxic / "safe" outputs on the toxic-to-cats checker pending qualified vet review.
- Privacy / COPPA: site promotes games and K–12 classroom materials; nonessential tracking and personalized ads stay off until reliable audience classification and compliant implementation are established.

## Restore

1. Set the relevant flag(s) to `False` in `_build.py`.
2. If restoring toxic safe verdicts: set `LEGAL_HOLD_TOXIC_SAFE_VERDICTS = False` in `_tools/gen_toxic.py`, run `python3 _tools/gen_toxic.py`, then `python3 _build.py`.
3. Rebuild with `python3 _build.py` and commit only after Joshua / counsel approval to deploy.
