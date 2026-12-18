# Quality Gates (all must pass before delivering any scene or video)

Picture
- [ ] Camera steady: no shake, handheld, Dutch tilt, whip pan, quick zoom
- [ ] ONE angle per scene; a second angle only with a written reason (new scene, key reveal, decisive impact, closing pull-out); 10 s or longer between changes; at most 6 changes per minute
- [ ] Feet visible in every fight and clash
- [ ] Eyes level, still at idle; mouth follows the voice
- [ ] Main cast intact and unchanged; at least 3 NPCs appear
- [ ] Hook-to-story bridge is smooth (uses 3 or more techniques)
Sound
- [ ] Every action has matching sound within 3 frames (hits, steps, doors, destruction)
- [ ] Voice fits the character and the emotion tag of the line
- [ ] Meme SFX at most 1/min; anime homage at most 1 per 2 min
- [ ] Music ducks under dialogue; no clipping; integrated loudness about -14 LUFS (YouTube)
Story
- [ ] Retention map followed; ending payoff delivered; series bible updated
Delivery
- [ ] Contact sheet made (1 frame per 10 s) and checked
- [ ] Rendered in chunks of 3 to 5 minutes, joined, and the join points checked
- [ ] Final video played end to end (frames and audio) before sending

Camera audit (run before delivering; the page enforces it, verify anyway)
- Letterbox bars are 28 px of 270 (about 10% each). In any shot with zoom 2.4 or less, characters' feet must sit inside the visible area; the page auto-lifts the camera to keep feet in frame. Close-ups (cu, mcu, ecu, insert, rack, face) may cut feet in dialogue only, never in fights.
- Dialogue and story sequences: no whip, Dutch or handheld; rotation 0; shake never shown (STEADY on).
- Showcase reels ("Shot reel", "Faces reel") are exempt on purpose; never use them as an episode.

## Fight gates
- [ ] Contact sheet of every hit and block frame: each strike tip touches the body or guard (no visible gap, no pass-through). `tools/fight_cap.js` prints the leftover px per strike; anything over 3 px gets another pass.
- [ ] Every attack has an answer (block, dodge, hit) and every exchange changes spacing, initiative or balance.
- [ ] At most 3 hero hits get the heavy kit (impact frame, flash, ring); the rest use the light or medium grade.
- [ ] Each impact sound lands on the contact frame after hit-stop remapping (from `fight_events.json`), and the music ducks during each hit-stop.
- [ ] Spin moves face the right way for fighters facing left as well as right.
- [ ] Fast pace: no idle stretch over about 1 s outside knockdowns; flurries break the guard; the momentum reverses at least twice.
- [ ] Afterimages sit behind the dashing fighter (never tint the fighter himself); launched fighters land inside the frame.
- [ ] Fight camera: cut-ins keep the face in frame (not during a dash); punch-ins return to the base shot; launches and the victory jump stay fully in frame.


## Automated checks (improvement pass) - run `tools/regress.sh [page] [out] [baseline]`
Per demo: page errors, frame count, camera-rule warnings, `motion_check.py` (TELEPORT > 7 px a frame, JITTER x flips,
POP-IN a character appearing mid-screen away from a door) and `visual_diff.py` against the stored baseline (mean pixel
difference > 6 on any sampled frame = CHANGED, with a before|after sheet diff.jpg). A CHANGED demo is looked at, not
auto-failed: intended changes become the new baseline with `REBASE=1`.
