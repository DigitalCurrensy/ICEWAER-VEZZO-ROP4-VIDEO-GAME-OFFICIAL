# ICEWEAR VEZZO - ROP 4
### 6 Mile Night Run

Official playable game for **Rich Off Pints 4**.

Drive the white ROP 4 sedan through Detroit night traffic. Collect Purple Pints. Thread Perfect Dodges. Fire Purple Boost. Post your rank.

**Play now:** [https://blue-cloud-787.higgsfield.gg/](https://blue-cloud-787.higgsfield.gg/)  
**Campaign site:** [https://richoffpints.com](https://richoffpints.com)  
**Stream the album:** [https://foundation-media.ffm.to/rop4](https://foundation-media.ffm.to/rop4)  
**Official visual:** [https://youtu.be/5SHpv38Vz3I](https://youtu.be/5SHpv38Vz3I)

Free. No signup. One run is about one minute.

![6 Mile Night Run - title screen](https://d8j0ntlcm91z4.cloudfront.net/user_36SLpLHo0MVI10STslhM0wOZWEK/hf_20260709_091202_d1a6f37d-5a5b-49cc-b979-4fc2afdeb792.png)

Ownership lock: [NOTICE](NOTICE) · [LICENSE](LICENSE)

---

## What this is

ROP 4 is Icewear Vezzo's album campaign **and** a luxury night traffic racer.

You are not downloading an app. You open the game in a browser, hit **Play**, and drive.

| | |
| --- | --- |
| Title | ICEWEAR VEZZO - ROP 4 - 6 Mile Night Run |
| Loop | ~60 seconds per run |
| Vehicle | White ROP 4 luxury sedan |
| City | Detroit night |
| Goal | Stack score across 6 miles. Share the rank card. |
| Cost | Free |
| Account | None |

Presented by **Iced Up Records**. Campaign site by **Digital Currensy Inc.** Playable build hosted on **Higgsfield**.

---

## Play / listen / watch

| Action | Link |
| --- | --- |
| Play the game | [blue-cloud-787.higgsfield.gg](https://blue-cloud-787.higgsfield.gg/) |
| Same game (`.app` host) | [blue-cloud-787.higgsfield.app](https://blue-cloud-787.higgsfield.app/) |
| Official hub | [richoffpints.com](https://richoffpints.com) |
| Stream ROP 4 | [foundation-media.ffm.to/rop4](https://foundation-media.ffm.to/rop4) |
| Official visual - *Can't Go For It* | [youtu.be/5SHpv38Vz3I](https://youtu.be/5SHpv38Vz3I) |
| Website source | [ICEWEAR-VEZZO-ROP4-WEBSITE](https://github.com/DigitalCurrensy/ICEWEAR-VEZZO-ROP4-WEBSITE) |

---

## Screenshots

![Title menu](https://d8j0ntlcm91z4.cloudfront.net/user_36SLpLHo0MVI10STslhM0wOZWEK/hf_20260709_091202_d1a6f37d-5a5b-49cc-b979-4fc2afdeb792.png)

More stills: [docs/MEDIA.md](docs/MEDIA.md)

---

## How to play

Full guide: [docs/HOW_TO_PLAY.md](docs/HOW_TO_PLAY.md)

1. Open the game. Hit **PLAY**.
2. Steer the white sedan.
3. Grab **Purple Pints** and cash.
4. Hit **Perfect Dodges**.
5. Tap **BOOST** on an open lane.
6. Share the rank card with `#ROP4`.

---

## What this repo is - and is not

This repo is the official public record:

- `index.html` - canvas shell. It loads `./game.js`, which is not in this tree.
- `strings.js` - every on-screen line
- `design/` - plan, thresholds, asset map, mobile notes
- `NOTICE` + `LICENSE` - ownership lock
- Screenshots and how-to-play

This repo does **not** contain the theme song, the 26 MB art pack, or a license to ship Icewear Vezzo.

Reading these files is not a license. See [NOTICE](NOTICE).

Official play stays on Higgsfield. This folder is the record, not the store.

> Repo folder name note: `ICEWAER` is a historical typo in the URL. The official spelling is **Icewear**.

---

## Source on this repo

| File | What it is |
| --- | --- |
| `index.html` | Canvas shell. It loads `./game.js`, which is not in this tree. |
| `strings.js` | Every on-screen line |
| `design/` | Design contract and QA notes |
| `NOTICE` | Plain-English ownership lock |
| `LICENSE` | All Rights Reserved |

```bash
python3 -m http.server 4173
```

That command serves this record. `./game.js` is not in the tree, so the module request 404s. The playable build stays at the Higgsfield URL above. Music and the art pack are not in this repo.

---

## Credits + rights

- Artist: Icewear Vezzo
- Label: Iced Up Records
- Campaign partner: Foundation Media
- Campaign + this repo: Digital Currensy Inc.
- Playable host: Higgsfield

You may read this source. You may play the official game. You may not ship this brand.
