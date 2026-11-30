# Snapshot

`house-pins.json` records `refs/heads/main` for the 11 houses and the Track 1 peers named in the 2026-11-30 law block, plus `agent-skills` and `dci-concept-ledger`.

The read date is 2026-11-30. The method is GitHub REST `GET /repos/DigitalCurrensy/<repo>/branches/main` field `commit.sha`. `git ls-remote` from this agent returned `Repository not found` for the private repos.

`dci.manifest.json` repeats those same SHAs. `scripts/check_record.py` fails if the two files drift.
