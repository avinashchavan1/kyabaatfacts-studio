# India outline check (7 Dec 2026)

Reference (owner-supplied): Survey of India, *Political Map of India*, 13th edition, January 2026,
https://surveyofindia.gov.in/UserFiles/files/POLMAP_ENGLISH-2026.pdf (© Government of India; used here only as the reference, not reproduced in the reel).

Outline used in the reel (`studio/engine/art/maps.js`): Natural Earth 1:10m admin-0, India point of view (POV IND), public domain.

Method: the sheet is Lambert Conical Orthomorphic. Fitted from the sheet's own graticule ticks (meridians 68°–92°E on the top/bottom
frame: residual < 0.01°; parallels 36°/32°/28° on the side frames: consistent cone constant n = 0.408), then the Natural Earth outline was
projected and drawn over the sheet in magenta (`overlay_*.jpg`). It follows the official international boundary all round: J&K and Ladakh
including Gilgit-Baltistan and Aksai Chin, Arunachal Pradesh, Sikkim, Gujarat (Sir Creek), the coasts, Andaman & Nicobar and Lakshadweep.
Result: the outline matches the official map at reel scale; any India map in a reel uses this outline.
