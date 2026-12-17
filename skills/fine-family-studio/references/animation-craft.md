# Animation Craft (apply in Phase 2; check before rendering)
Motion
1. **Anticipation, action, follow-through**: every move has a short wind-up, the hit, then a settle (about 3-6 frames each). No instant starts or stops.
2. **Fight choreography sheet** (required before any fight): beat list with Attacker | Move | Defender response | Foot plan (both feet shown) | Hit-stop frames | Camera frame. Approved by the director before rendering.
3. **Weight**: heavy characters (Brick, Mayor, Tock) move slower with larger follow-through; light ones (Pip, Mina) quicker and bouncier. Match body type.
4. **Gait**: long stride, hip sway, arm swing, feet always planted (no sliding). Idle: stand with weight shifted, tiny breathing, eyes still and level.
Acting
5. **Face plan per line**: small reaction before the line, hold after it, face change matches the emotion tag. Subtle beats beat constant changes.
6. **Mouth**: syllable-based shapes synced to the voice track; closed on pauses.
Staging
7. **Silhouette and focus**: one clear subject per shot, readable against the background, space in front of where someone looks; rule of thirds for wides.
8. **Environment storytelling**: weather and time of day shift slowly with the story's mood; never cut abruptly except on purpose.
Impact (no shake)
9. **Impact language**: hit-stop by grade, a 1-2 frame white flash on the fighter who is hit, a knockback slide with dust, and on hero hits only an inverted impact frame and a small ring (see master-prompt.md, "1v1 fights and hit weight"). No push-in during an exchange. Camera shake stays off.
Look
10. **Palette per scene**: limited palette; warm tint for safe, cold for danger; mood tints on bodies; consistent light direction.

Page look settings already applied (do not undo): whole-number canvas scaling (crisp pixels), items at 75% size (umbrella and flower stay 100%), soft 3-row ground shadows scaled by body size, no dither on coats.
Still to improve: darker far-background layer for depth, building cast shadows, warm window glow at dusk, wider sidewalk with curb/cracks, per-scene palette grading.

## One angle per scene (camera rule, enforced by the page)
- Every scene gets ONE master angle for its whole length. Default picks: two characters talking = two-shot; group or fight = wide (feet always visible); one character alone = full; establishing places = extra wide.
- A second angle is allowed ONLY when needed, and each use must name its reason in the shot list. Valid reasons: (1) a new scene or place starts; (2) a key story reveal the audience must read (a face, a letter, a weapon); (3) a decisive impact or twist that the master angle cannot show; (4) the closing pull-out. "Variety" or "it was getting boring" is not a reason.
- Never change angle within 10 seconds of the last change. Change by dissolve or a slow push or pull, never a whip, Dutch tilt, handheld or shake.
- In the page, define scenes as `SEQ.name.scenes=[{t:start,id:shot}]`; add `need:1` to the rare extra shots that pass the reasons above. Showcase reels ignore this on purpose.

## Cloth (Cycle 18)
Coats, dresses, cardigans, whites, jackets and hoodies move on a damped spring (`e.cl`, `e.clv` in pose): they drag behind walkers, overshoot and swing when a character stops, lag when jumping (`P.cy`), splay and ride up when sitting (`P.sitk`, bob over 6), ride up when arms go over the head (`P.armk`), and blow in storm, rain or leaves outdoors (not in rooms). Tune the spring in pose (stiffness 95, damping 10.5). Scarf tails follow the same value.
