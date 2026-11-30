# Alignment

Read on 2026-11-30 against main `9105580dde2bdd0a70a4daa41fc1c5b9debade54`. This file records contracts that were verified. It does not add a game, a score store, or a sign-in.

## Concept

`concept_id` is 55.

Proof: `DigitalCurrensy/dci-concept-ledger` commit `049670cca086fa75bb7c0738ff573dfcd756de7c`, `MASTER.json` `repo_index` entry for `DigitalCurrensy/ICEWAER-VEZZO-ROP4-VIDEO-GAME-OFFICIAL`, `parent` 55. The row name is Icewear Vezzo ROP 4. Status on that commit is shipped. House on that row is none. `MASTER.tsv` leaves the `repo` column empty because `DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE` shares the row. Both repos are in `repo_index`.

## Pins

`snapshot/house-pins.json` and `dci.manifest.json` hold the same SHAs. Each SHA is the `commit.sha` from GitHub REST `GET /repos/DigitalCurrensy/<repo>/branches/main` on 2026-11-30. `git ls-remote` from this agent returned `Repository not found` for the private repos, so the REST read is the source.

## Event envelope

Pinned file: `DigitalCurrensy/schema-house` `docs/contracts/DciEventEnvelope.v2.1.schema.json` at commit `1c9297325887cc9323528aff7cc9653964f78203`, blob `b7d6541726f00d71bfc2911024a447309be728d4`. The document says schemaVersion 2.1.0. The instance `version` const is 2.

The `product` enum in that file is hook, clip, got, artist_geo, sideline, agent, music, sports, checkout, lake, prompt_library, concept_ledger, workflow. This repo is not in that enum. This repo emits no envelopes. A future event would need a schema-house change first. Money fields in that schema are integers. `subject_is_minor` true requires `export_class` `internal_only`. This repo stores no personal data, so it does not emit that event.

Schema-house draft PR #28 registers hook and clip money event types. This repo does not ask that PR to add a ROP 4 event. Schema-house drafts #7 and #8 are frozen and were not edited.

## API house

On api-house commit `dbdf25ae145c1a7cc3f2cf13454ddb14bb142269`, `contracts/openapi/` contains `ai-agent-run.openapi.yaml`, `common-envelope.openapi.yaml`, `music-rights.openapi.yaml`, `sports-recruiting.openapi.yaml`, `webhooks.openapi.yaml`, and `workflow-engine.openapi.yaml`. No filename is a ROP 4 or game-score contract. This repo does not call the gateway.

`gateway/src/operations.ts` was not opened in this pass. Whether that file names this product is UNKNOWN.

## Auth

README and `docs/DATA.md` say there is no signup. No auth library is imported. No Better Auth, next-auth, Clerk, or Auth0 code is added. `dci-auth` main is pinned and is not called. A future account, only if the founder asks, uses `dci-auth`.

## Revenue and traction

`price_cents` is 0. README says the game is free. Concept ledger row 55 says no revenue recorded. Play counts, rank totals, and leaderboard size are UNKNOWN. There is no writer from this repo back to the ledger. Do not invent those counts.

## Engine

`git ls-tree` of this main has no `game.js`. `index.html` references `./game.js`. `docs/DATA.md` says the engine source is not in these GitHub repos. Do not add a substitute engine.

## Privacy

This repo does not store minors' data. It does not store Aubrei Smith's data. It has no Mac Mini service. A future listener stays on loopback or Tailscale.

## License

`LICENSE` stays All Rights Reserved. `NOTICE` forbids changing it to MIT, Apache, GPL, or CC0. No dependency was added, so the allowlist was not used to approve a new package.

## dci-check

`dci-check` was not run. It is not on PATH. GitHub code search of `DigitalCurrensy/dci-toolkit` for `dci-check` on the default branch returned no file. `git ls-remote` of that private repo returned `Repository not found`. `scripts/check_record.py` checks this record only. A pass of that script is not a `dci-check` pass.

## Open PRs on this repo

`gh pr list --state open` on 2026-11-30 returned an empty list. No path was skipped because another open PR owns it.
