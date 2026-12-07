# Improvement plan 2 (owner, 7 Dec 2026: "All 8") — resumable checklist

Approvals given up front (owner, 7 Dec 2026):
- Scope: all 8 items below.
- Profile picture / banner (item 6): prepare, SHOW the owner, upload only after the owner says yes.
- Remakes (item 8): the next 5 Vox-topic reels in the queue (history, money, words, inventions, firsts); visuals only, never re-record.
- Pre-approved without asking again: new open-licence download sites on the network allowlist (say which), ElevenLabs voice credits,
  template PRs (open + merge), DB migrations 0019–0021, "anything" else needed for this plan.
- Still never: posting/publishing (the owner posts from the app), changing the locked mascot's look.

Checklist (tick + commit after each):
- [ ] 1. Bean in every Vox reel with a job: opening reaction, points at the proof photo, holds the FOLLOW card (kit helpers + defaults).
- [ ] 2. Stronger first second: the surprising claim in big type on frame 1, under the tearing sheet (kit `hook.claim`).
- [ ] 3. Tighter pacing: a change every 1.5–2 s (kit check that flags still stretches > 2 s; fix them in R024 + new reels).
- [ ] 4. Vox look per category: paper palette per category (channel.json categories → `VOX` palette), applied by `VOX.reel({ category })`.
- [ ] 5. Cover style with Bean: Bean + one bold claim on every Vox cover (kit `VOX.coverCard`).
- [ ] 6. Bean profile picture + YouTube banner: make, show owner, upload after yes (`brand/kit`, `scripts/brand.py`).
- [ ] 7. Captions: key words bigger, numbers pop in the brand colour (kit caption).
- [ ] 8. Remake the next 5 Vox-topic queued reels in the Vox look (render, check, upload for review).
- [ ] 9. Apply DB migrations 0019–0021 (approved).
- [ ] 10. R024 v5 with 1–5 + 7, template sync, CLAUDE.md rules.
