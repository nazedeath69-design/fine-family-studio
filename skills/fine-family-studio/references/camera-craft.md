# Camera Craft (researched; apply to every scene)

## Research findings and how the studio applies them
1. **Master wide shot first.** Show all speakers in one wide so viewers always know where everyone is (Videomaker, dialogue scenes). -> Each scene's one angle is a master: two-shot, wide or full that includes every character in the scene.
2. **Headroom.** Keep eyes near the upper third; never cut the top of the head unless deliberately claustrophobic; tilt up when zooming in (Wikipedia, Headroom). -> The page auto-frames so the hat and head always sit inside the visible area, with letterbox bars accounted for.
3. **TV safe area.** Viewers lose about 5% at the edges. -> Keep 5% margin; the page adds a 28 px margin around the group.
4. **Over-the-shoulder split.** Speaker about two-thirds of frame, listener's back about one-third; never 50/50 (Videomaker). -> Use only as a justified second angle.
5. **30-degree and 180-degree rules.** Change angle by at least 30 degrees or not at all; stay on one side of the action so characters do not swap sides (Videomaker, Adobe). -> One angle per scene avoids both problems; on a justified second angle keep each character on the same screen side.
6. **Fights: wider and longer.** Wider shots and longer takes keep choreography readable; stage fighters facing camera; keep fighters distinct from the background by costume and light contrast (PremiumBeat). -> Fights use the wide master, both fighters facing the camera side, no shake.
7. **2D camera smoothing.** A hard-locked camera causes nausea, especially vertical bobbing. Use damping (close a fraction of the gap per frame), dead zones (camera ignores small movement), separate X and Y handling, and a speed cap (Game Developer, 2D platformer camera). -> Camera follows stable positions (not animated body parts), uses a dead zone (about 5 px / 4 px / 8% zoom), and moves at a damped rate; max camera speed after a cut is about 150-200 px/s.
8. **Ease in and out** every camera move (Toon Boom, Storyboard Pro). -> All camera moves ease; no linear or instant moves except the planned scene cut.

## Hard rules
- One angle per scene (see animation-craft.md). Framing check passes before delivery: head, hat and feet inside the visible area (below the letterbox), no character half cut by a screen edge (fully in or fully out), characters waiting off-screen are not included in the frame.
- Characters must never stand within 17 px of the world edge in a framed shot (they would be half cut); the test sequence clamps positions to 17-223.
- Never frame a close-up tighter than the head plus hat with 5 px headroom.
- No whip, Dutch, handheld, shake; dissolves between scenes.

## Verify
Run `node tools/camera_audit.js` (Playwright) on each sequence: it reports head-cut %, edge-clip %, feet-cut % and max camera speed. Targets: head-cut 0%, feet-cut 0% in wide shots, edge-clip under 2% (transitions only), speed under about 200 px/s.

Sources
- Videomaker, How to Shoot Dialogue Scenes: https://www.videomaker.com/article/c06/17657-how-to-shoot-dialogue-scenes?amp=1
- Wikipedia, Headroom (photographic framing): https://en.wikipedia.org/wiki/Headroom_(photographic_framing)
- PremiumBeat, Directing fight scene cinematography: https://www.premiumbeat.com/blog/directing-fight-scene-cinematography/
- Game Developer, Camera logic in a 2D platformer: https://gamedeveloper.com/design/camera-logic-in-a-2d-platformer
- Adobe, What is the 180 degree rule: https://www.adobe.com/creativecloud/video/discover/what-is-the-180-degree-rule
- Toon Boom, Adding ease-in and ease-out to a camera animation: https://docs.toonboom.com/help/storyboard-pro-20/storyboard/camera/add-ease.html

## Shot types in fight_cap (improvement pass)
`wide`, `two` (o.a/o.b), `track`, `push` (slow push-in), `single` (o.who at z 2, lead room, feet in; `x` locks it on a
spot the subject walks into), `insert` (close on o.who's hand or o.x/o.y, z 3.2), `face`, `floor`, `ots`, `low`.
All steady. The capture prints `camera:` warnings for shots under 10 s or more than 6 cuts a minute (fights opt out per
shot with `{ok:1}`), and the regression counts them. Pattern for street scenes: wide (establish) -> single on the
moment that needs reading (a reflection, a face) -> wide (the next action), each 10 s or more.
