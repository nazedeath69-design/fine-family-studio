# Master Fix Directory and Facial Expression Mission (director's blueprints, round 8)

Two documents from the director: the "Master Fix Directory & Production Blueprint" and the "Facial Expression Improvement Mission".
This page maps every item to what the studio does now and where it lives. The director's standing rules win where they differ:
no camera shake, handheld or whip pans (the blueprint's "2-5 px shake" and "whip-pans" are therefore 0), and no copyrighted styles
or characters (the blueprint's genre benchmarks are not used as references).

## Identity lock (section 2)
- `library/identity_lock.json`: palette, head, hat and accessories for the Fine family, Dot, Brick, Krell (`krl`) and Keepers 1-4.
- `tools/identity_audit.js`: any change to a locked character is DRIFT; two NPCs with the same look within 40 px are a CLONE.
  Run it before every render round; `--lock` only after the director approves a design change.
- Sprites are generated from these specs every frame, so a locked spec cannot drift mid-scene. The monocle is drawn on the far eye,
  flips with the sprite, and the glasses are drawn as square frames (never warped).

## NPCs (section 3)
- NPCs are drawn 22 % less saturated than the cast (`saturate(.78)` in the page's character draw), so the cast leads the eye.
- Startle reactions are staggered 2-9 frames per person (`STARTLE` in fight_cap.js); nobody flinches on the same frame.
- NPC faces sit one notch under the cast (brows at 60 %, no held wide eyes, sweat or tears): `faceCap` in the page.

## Combat (sections 4, 5, 7)
- Pelvis-first chain, counter-balance arm, smears, hit-stop and the 3-step get-up (`getup`: down, elbow, knee, guard) were already
  in the move set (R1-R7). New: eyes lead every turn (0.25 s), Brick's heavy strikes crumble dust under his planted feet on the windup.
- Impact frames: one frame of black silhouettes on white with speed lines aimed at the hit, faded radially into the normal
  picture, then a soft local glow. No invert frames, no full-screen strobe (fight_cap.js).
- Building breach, 5 beats: telegraph (the strike), departure (knockback flight), facade cracks a few frames before the wall breaks
  (new), interior dust hold 2.6 s (new), and the scar stays (the hole and rubble persist in later scenes).
- Ruin holes are jagged breaches with a broken floor slab, bent rebar, snapped bricks, hanging dust and cracks running out (new).

## Camera and comfort (section 6)
- Steady camera, no roll, no spins; cuts and push-ins only (existing rule). 180-degree and screen-side continuity:
  `episodes/one_turn/scenes/continuity.js` (0 flags).
- `tools/strobe_qc.py VIDEO`: WCAG 2.3.1-style check, more than 3 flashes in any second fails. Run on every assembled episode.

## VFX cleanup (section 8)
- Every filled circle is drawn as a pixel disc (no anti-aliased blobs); smoke and dust puffs get ragged rows and a dithered rim.
- Beams and lasers have a travelling pulse, a taper at the source and sparks (no flat bars).
- Krell's scan keeps the sweep and the reticle brackets on the target; the floating HUD panel and bar graph are gone.
- The floating "!" stamp is replaced by surprise lines on the head.

## Sound (section 8)
- New real recordings (CC0): distant sirens over the ruins and the night plaza, Keeper servo whirs on their head turns.
  Sub-drops are not used: they would be synthesized.

## Facial Expression Mission (01b)
- Blink on every mood change; the old face holds 2 frames under the closing lids (no "sticker pop").
- Peak marks (wide eyes, sweat) last only a short beat after the change, never a whole line.
- Ceilings: Fine controlled (brows 60 %, alarm = a short lid lift, mouth stays a line); Krell composed (half-lidded authority,
  surprise = a 2-frame brow twitch, anger without a wide yell); Mina and Gramps a notch softer; Pip, Dot and Brick full range.
- Lip sync: 3 shapes (closed / half / open), each held at least 3 frames, mapped from the Rhubarb cues.
- Keepers act with the optic only: a narrow slit when hostile, a flickering ring when scrambled, a dim bar when stunned or shut down.
- Not done yet: per-eye micro-asymmetry and rim light on faces (needs per-eye face drawing).
