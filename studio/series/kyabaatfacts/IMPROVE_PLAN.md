# Improvement plan 2 (owner, 7 Dec 2026: "All 8") — resumable checklist

Approvals given up front (owner, 7 Dec 2026):
- Scope: all 8 items below.
- Profile picture / banner (item 6): prepare, SHOW the owner, upload only after the owner says yes.
- Remakes (item 8): the next 5 Vox-topic reels in the queue (history, money, words, inventions, firsts); visuals only, never re-record.
- Pre-approved without asking again: new open-licence download sites on the network allowlist (say which), ElevenLabs voice credits,
  template PRs (open + merge), DB migrations 0019–0021, "anything" else needed for this plan.
- Still never: posting/publishing (the owner posts from the app), changing the locked mascot's look.

Checklist (tick + commit after each):
- [x] 1. Bean in every Vox reel with a job: opening reaction, points at the proof photo, holds the FOLLOW card (kit helpers + defaults).
- [x] 2. Stronger first second: the surprising claim in big type on frame 1, under the tearing sheet (kit `hook.claim`).
- [x] 3. Tighter pacing: a change every 1.5–2 s (kit check that flags still stretches > 2 s; fix them in R024 + new reels).
- [x] 4. Vox look per category: paper palette per category (channel.json categories → `VOX` palette), applied by `VOX.reel({ category })`.
- [x] 5. Cover style with Bean: Bean + one bold claim on every Vox cover (kit `VOX.coverCard`).
- [x] 6. Bean profile picture + YouTube banner: make, show owner, upload after yes (`brand/kit`, `scripts/brand.py`).
  (done 7 Dec: owner picked the ink avatar + banner; files uploaded to the studio. The owner taps "Apply brand to YouTube" (banner); profile pictures on Instagram/YouTube are set by hand: the APIs do not allow it.)
- [x] 7. Captions: key words bigger, numbers pop in the brand colour (kit caption).
- [x] 8. Remake the next 5 Vox-topic queued reels in the Vox look (render, check, upload for review).
  (art done 7 Dec for R002, R008, R012, R014, R021, stills checked; renders run one at a time from the queue)
- [x] 9. Apply DB migrations 0019–0021 (approved).
- [x] 10. R024 v5 with 1–5 + 7, template sync, CLAUDE.md rules.

## Status (7 Dec 2026, 21:55 UTC)
All items done. In the app for review: R024 v6, R002, R008, R012, R014, R021 (Vox remakes, rendered, checked, uploaded).
Owner to do: tap "Apply brand to YouTube" (banner); set the Bean profile picture on Instagram/YouTube by hand.
Next pass: pace_check still flags a few 2–3 s soft spots (R008 ~30 s blank plan sheet, R012 29.7 s / 40.7 s, R021 ×3, R014 ×2, R024 9–11.7 s);
more real photos for R012/R014/R002 when Wikimedia Commons stops refusing requests (HTTP 429).

## Polish pass (8 Dec 2026, 01:40 UTC)
Pacing filled on spoken words in all six Vox reels; re-rendered and uploaded: R024, R008, R021, R002, R012, R014.
pace_check: 0 still stretches > 2 s in R024, R021, R002, R012, R014; R008 has one 2.2 s (28.9–31.1 s, city plan landing).
New photo: R002 Taj gardens + main gate (Biswarup Ganguly, CC BY 3.0). Still to do when Openverse/Commons stop refusing (429):
R012 an early cash machine / honestly labelled ATM; R014 an Akbarnama hunting painting and an Ain-i-Akbari page; R002 Makrana quarry.
