# Motion Library (built into assets/fine_family_pixel.html)
Use: `moveP(I, name, k, x0, dir)` with k = 0..1 progress through the move. It writes I (the pose input) for that frame. Durations are in `MOVES[name].d` seconds.
Each move is a list of key poses that are blended smoothly. A key with e:"out" snaps fast into that pose (used for hit frames) and e:"in" eases in (used for landings).
Hand targets with hRel:1 are measured from the character's own shoulder in arm lengths (1 = straight arm), so every body size reaches. `reach` above 1 stretches the limb on the hit frame (squash and stretch).
Fast fists and feet leave a white smear trail automatically (P.smN / P.smF / P.smK).
Strikes play in side view (v:"s"); fighting-game references read best in profile.

| Move | Dur (s) | Key poses |
|---|---|---|
| walk L/R/up/down | loop | 4 directions; the view is picked from velocity (s, f = toward camera, b = away) |
| run | loop | `run:1` or speed > 36: 45% longer stride, higher knees, flight bounce, forward lean .17, pumping fists |
| jump | .95 | crouch (squash .9), takeoff (stretch 1.12, arms up), apex tuck (both feet up), fall, landing squash .88 |
| punch (jab) | .55 | guard, load, straight arm + stretch 1.3 with a step in, hold, guard |
| cross | .6 | far-hand straight punch, hip turn, step in 4 |
| uppercut | .7 | dip low, rising fist up and forward, small hop |
| haymaker | .75 | wind back high, wide hook through, follow-through low |
| kick | .75 | chamber knee, extend, hold, rechamber |
| highkick | .85 | chamber high, extend to head height, lean back .4 |
| spin (twist) | .7 | turns through the views s, f, s mirrored, b, s (a 360° turn in pixel art) |
| spinkick | 1.0 | back-turn spin into a high kick |
| swing | .8 | two-hand overhead wind-up, chop down through, follow-through (weapons: strikeP) |
| crouch / duck | 1.0 | squash low with a guard, hold, rise |
| dodge | .9 | hop back 12 px with a back-lean, recover, return |
| hurt | .9 | recoil back with a head snap and open hands, slump, recover |
| block | .8 | forearm guard up in front of the face (drawn over the head), chin tucked, impact push-back 3 px, hold |
| fall | 1.2 | recoil, tip back (rot −.4), fall (rot −1.2), land flat (rot −90°) with a small bounce, lie with eyes half closed |
| getup | 1.3 | from lying: push up with both hands, sit up (rot −.8), kneel (squash .84, hand on the ground), rise with a small stretch |
| climb | .8 / cycle | back view; hands alternate above the head, feet step up; each cycle climbs 14 px (add n*14 to hop). Ladder prop: spawnItem('ladder', x, -2) |
| victory | 1.5 | crouch, jump with a fist pump (far arm, so it shows in 3/4 view), land, two more pumps, happy face |
| carry | .45 then loop | bend, lift a box (hold:"box" draws it between the hands, near hand in front), carry at chest with a slight back-lean while walking |
| push | .5 then loop | lean in .4, flat palms forward at crate height, effort brow; move x slowly (12 px/s) with a 'crate' prop just ahead |
| pull | .5 then loop | lean back .32, gripping fists, walk backwards slowly with the crate in front |
| crawl | .9 / cycle | hands and knees: deep kneel (bob 13) + forward lean, hands and knees alternate; move ~9 px/s |
| sit | 2.6 | front view: hinge forward, lower (bob 10), settle with a small squash, rest happily, lean forward and push up to stand. Hold k=.5 to stay seated. Use a wide seat (bench 46 px or sofa) — a 15 px chair hides behind a seated body |

Timing (combat-design frame data): startup ~6 frames, active ~4, recovery ~12 at 60 fps. Hit-stop: light 3–5 frames, medium 6–10, heavy 12–18 (these are 60 fps numbers; the studio renders at 30 fps and uses block 2, light 3, medium 5, heavy 9, see "Hit weight kit" below).
Demo: `node tools/moves_cap.js outdir` renders every move with labels. `node tools/movesheet.js page.html out.png <id> move1,move2` makes a key-pose sheet (8 samples per move, springs simulated).
Faces: `node tools/faces.js page.html out.png q|f` makes head close-ups by mood.
Body rotation: I.rot (radians) rotates the whole sprite, snapped to 22.5° steps with nearest-neighbour pixels (pixel-art rule), and re-grounds it so a lying body rests on the floor.
I.front:1 draws the near arm in front of the head (blocks, guards). Mood and switch fields (mouth, happy, brow, front, hold, hRel) switch at the midpoint between keys; they are not blended.
Props: 'crate' (22x24, push/pull) and 'ladder' (12x96) were added; 'bench', 'sofa', 'chair' existed. Also added: 'parcel' (12x10, a small box for pick up and throw), 'door' and 'dooropen' (30x62, a framed door; swap to the open one on the pull).

| Move | d (s) | Keys | Tool side |
|---|---|---|---|
| pickup | 1.1 | squat and reach to the floor (.3), grip (.42, `hold:"box"` from here), rise (.75), carry pose (1) | show a `parcel` prop at x+13 until k=.36, then the held box takes over |
| throw | .85 | starts from the carry pose; underhand heave: box low and back (.35), launch forward and up (.52, reach 1.3), release (.58, `hold:"none"`), follow-through | spawn the flying `parcel` at k=.55: x += 70*t, z = 24 + 90t - 260t^2 until it lands |
| opendoor | 1.6 | reach to the handle (.2), turn (.32), pull back (.5), sweep the arm wide (.62), step through (dx 6, then 16) | `door` prop at x+8 behind the character (y -3); swap to `dooropen` at k=.45 |

The chibi head hides anything held above shoulder height, so heaves and carries stay at chest height or lower. Demo: `ONLY="PICK UP,THROW,OPEN DOOR" node tools/moves_cap.js frames/`.

## Contact solver (1v1 fights)
- tools/fight_cap.js runs dry passes (up to 8) before capture, moving only strikes still off by more than 1 px, in half steps, and stops once all are within 1 px. The final render measures again and prints px off target per strike. Each pass measures the strike tip (the attacker's furthest opaque pixel at full reach) and the target's front edge at that height. It then shifts the attacker so the tip sits 2 px inside the body or guard. The hit flash is placed at the measured tip and fires on the full-reach frame.
- moveP: a key's `dir` is discrete and relative to the fighter's facing (spin moves were NaN / wrong-way for fighters facing left before this fix).

## Hit weight kit (fight_cap.js / fight_audio.py)
- Hit-stop (frames at 30 fps): block 2, light 3, medium 5, heavy 9. Each frozen frame is re-rendered so the effects keep animating while the bodies are frozen.
- The fighter who is hit turns white for the first 2 frozen frames (3 on heavy hits). Heavy hits also get one inverted "impact frame", a light flash, and a small ring.
- Knockback slide: 3 / 7 / 12 world px by grade, eased out over 0.3 s, held until that fighter's next walk segment. Plus a squash (sx up, sy down) that settles in about 0.1 s, a dust skid at the feet and sweat drops thrown in the hit direction.
- Audio: the body hit is pitched down by grade, with a low layer and a sub-bass thump (110 to 38 Hz). Medium and heavy hits add a boom. The music bed ducks to 8% through each hit-stop and cuts out 60 ms before a heavy hit.
- The camera never shakes: the weight comes from the timing, the flash and the knockback.

## Acrobatic and close-range moves (side view, `moveP`)
| move | d (s) | hit key | height | notes |
|---|---|---|---|---|
| dive | 1.2 | – | – | crouch, superman launch (rot π/4→π/2), belly slide, rise; ends dx 62 |
| roll | .8 | – | – | tucked forward roll, rot 0→2π, dx 28 |
| tackle | .9 | .5 | −26 | low shoulder charge, ln .85, dx 26; follow with `launch` or `fall` on the receiver |
| flykick | 1.0 | .52 | −30 | crouch, hop 18, side kick fFt [24,−26], land dx 26 |
| sweep | .8 | .45 | −4 | low crouch, leg along the floor; receiver should `fall` |
| knee | .6 | .45 | −22 | clinch hands high, knee up |
| elbow | .55 | .45 | −34 | short-range, dx 4 |
| headbutt | .7 | .5 | −40 | lean back, snap forward |
| backflip | 1.0 | – | – | rot 0→−2π, dx −18 (escape/evade) |
| slide | 1.0 | – | – | baseball slide, rot −π/8, dx 32 (under a high strike) |
| wallkick | 1.2 | .6 | −30 | run at a wall, plant, push off, turn, flying kick back; ends dx −26 facing the other way |
| grab + thrown | 1.2 | .3 grip, .78 slam | −32 | two-body: thrower lifts the receiver over the head and slams them behind, then turns round |
| tacklefall + tackled | 1.4 / 1.0 | .43 | −26 | two-body: tackle that takes both to the floor; attacker lands on top, pushes up, hops back |
Strikes are registered in fight_choreo.js (D/HK/HT) and fight_cap.js (ATK) so the contact solver and swish audio cover them. Demo: `ONLY="DIVE,ROLL,TACKLE,FLYING KICK,SWEEP,KNEE,ELBOW,HEADBUTT,BACKFLIP,SLIDE" node tools/moves_cap.js out`.

## Two-body moves in a fight (fight_choreo.js)
- `C.wallKick(t0,'ins',{g:3})`: the attacker faces the wall (helper turns them), ~12 px from it; put the wall in `PROPS:[{k:'wall',x,y:-2}]`.
- `C.grabThrow(t0,'vil')`: rows ~39 px apart (bodies ~46 px: chibi grips are at the head). The receiver lands ~72 px past where they stood, gets up and turns. Returns the receiver's guard time.
- `C.tackleFall(t0,'ins')`: start ~50 px apart (running tackle). Receiver is driven back 28 px and gets up; attacker ends 24 px forward.
- Every move with travel (`END` table) moves the fighter's next row to where the move ended, and `FLIP` moves turn them; no snapping back.
- Grip and tackle contacts are `'nokb'` hits (no knockback: the reaction move carries the travel) and the solver only measures up to contact. Slams are `'fall'` events tagged `'slam'` with a 5-frame hit-stop.
- Rotation rule: the engine rotates a sprite around its FEET. For any rotating key set dx = wanted body centre − ½ body length × sin(rot) (½ length ≈ 24, tucked ≈ 18), or the body's mass jumps sideways when it goes upside down.
- Demo: `node tools/fight_cap.js out tools/fight_demo_grapple.js && (cd out && python3 ../tools/fight_audio.py)`. `FRAMES` sets the length (default 900).

## Abilities (page effects layer + moves)
Effects are drawn by the page from move keys, so every capture tool shows them: `aura` (flickering outline + rising sparks, gold; Tock purple, see `ABC`), `glow` (eyes), `laser` (eye beam that stops at the foe or their shield, with sparks), `orb` + `shot` (charged energy ball, then a projectile that bursts on the foe), `shield` (energy bubble in front), `tp` (teleport light column), `quake` (ground shockwave ring + debris, 0→1 progress), `trail` (speed lines). All default to 0.
| move | d (s) | notes |
|---|---|---|
| takeoff | 1.0 | crouch, launch with fist up and a ground ring, ends hovering (hop 40) |
| hover | 1.0 | loop, bobbing at hop 40 |
| flydash | 1.0 | from hover: horizontal superman flight, 90 px |
| land | 1.0 | drop from hover into a superhero landing with a shockwave |
| laser | 1.4 | hands at temples, eyes glow, beam .35–.8 |
| blast | 1.3 | charge orb at the hip, push both palms, shot flies ~340 px/s |
| powerup | 1.6 | aura grows, arms up roar, ground ring |
| teleport | .8 | squeeze into a light column, reappear 50 px ahead |
| blinkbehind | .8 | same, 80 px ahead and facing back (behind the foe) |
| shield | 1.4 | palms forward, bubble up .3–.85 |
| groundpound | 1.2 | jump, double-fist slam, shockwave travels ~160 px/s |
Fight helpers (fight_choreo.js): `C.laser(t0,a,{res:'hit'|'shield'})`, `C.blast(t0,a,{launch})`, `C.groundPound(t0,a,{reach:75})`, `C.fly(id,t,'takeoff'|'hover'|'flydash'|'land'|'teleport'|'blinkbehind'|'powerup')`, `C.turn(id,t)`. Ranged hits are tagged `'ranged'` (no contact solving) and the receiver's reaction is timed to when the beam/shot/wave arrives. Sounds: zap, charge, teleport, whoosh events in fight_audio.py. Title and end cards: `TITLE`, `SUB`, `WINNER` (null hides). Demo: tools/fight_demo_abilities.js.

### More powers
Keys: `tk` (prop lifted in a glow, 0→1), `tkt` (thrown, 0→1), `tko` (which prop, default crate), `fire` / `ice` (breath cone from the mouth), `clone` (two copies spread out), `crush` (copies rush the foe), `beam` (two-handed energy beam), `bp` (beam power, .5 = even).
| move | d (s) | notes |
|---|---|---|
| telekinesis | 2.0 | hand up, crate rises ~30 px ahead, wind back, hurl (~280 px/s), shatters on the foe |
| firebreath / icebreath | 1.6 | inhale, lean in, particle cone up to 110 px, the foe flickers with flames / frost |
| clones | 1.6 | hand sign, two copies split off, rush and vanish on the foe |
| beam | 2.4 | charge at the hip, palms out, thick beam .35–.9 |
| beamwin / beamlose | 2.4 | for a clash: the meeting point moves by the difference in `bp` and reaches the loser at .85 |
Beams only clash when the two fighters face each other. Helpers: `C.telekinesis`, `C.breath(t0,a,{ice})`, `C.clones`, `C.beam`, `C.beamClash(t0,winner)`. Falls need ~70 px of floor behind the receiver; reset accumulated knockback with a `go` row. Demo: tools/fight_demo_powers.js.

### Lift, struggle, burning props
- `tklift` + `levitated` (2.4 s, two-body): the receiver floats up to hop 38 in the attacker's glow (`tkheld` key, outline + orbiting sparks + a wavy link to the attacker's hand), struggles, and is slammed down at .78 into the fall pose (get up follows). Helper `C.tkLift(t0,a)`.
- `strugglewin` / `strugglelose` (3.6 s): long beam clash; the meeting point swings toward the winner, back, then pushes through at .85. `C.beamClash(t0,win,{slow:true})` also sets the video's slow motion (`C.SLOW`) over the final push; export `SLOW:C.SLOW`. Pair it with a slow push-in (`'two'` shot, `ease:true`). One slow-motion window per video.
- Props (world items, e.g. `PROPS:[{k:'crate',x,y:-1}]`) in a breath cone react: fire sets `it.burn` (flames, smoke, glow, charring; burns ~7 s then smoulders), ice sets `it.frozen` (frost tint, icicles). Fire melts frozen props and ice puts fires out. Demo: tools/fight_demo_powers2.js.

### Ignition, fire damage, burning throw
- Hot impacts light flammable props (crate, parcel, bench, door, ladder; not small items): a laser where it stops (at the foe or their shield, within ~10 px), a beam end (~14 px; under a beam clash ~10 px, falling sparks), a blast's burst (~24 px). Breath still lights anything in its cone.
- Fire damage: anyone within half a prop's width + 6 px of a burning prop (first 7 s) is set alight for 3 s (flames up the body, smoke, warm glow). Key `onfire` (0-1) does the same from a move.
- `hotfoot` (1.2 s): hops forward ~12 px out of the fire, patting the flames out, `onfire` 1→0. `C.burn(id,t)` adds it with a fire sound and a light no-knockback hit.
- Telekinesis now takes the nearest real prop within 70 px (a burning one first), floats it from where it stood to the lift point over the attacker's head, and throws it; a burning prop flies with flames and a spark trail and sets the foe alight on impact. With no prop near it still conjures a crate. Timing is unchanged.

### Fire spreading, extinguisher, scorch marks
- Spreading: a prop that has burned 1.5-7 s lights any flammable prop it touches (edges within 6 px), so a row of props catches one after another (~1.5 s per step).
- `extinguish` (2.0 s): red extinguisher in hand (`ext` key), water cone ~110 px (`water` key; not stopped by the foe, it splashes past). Puts out burning props (they stay charred, steam and drip for 3 s, and won't relight for 10 s) and burning fighters (steam off them). `C.extinguish(t0,a,{res:'hit'|'none'})`: 'hit' makes the foe sputter (hurt, no knockback). Sounds `water` (spray) and `steam` (sizzle).
- Scorch marks: every prop that catches leaves a soot mark on the pavement that darkens as it burns and stays after the prop is gone or thrown.

### Smoke drift, puddles and slips, sprinklers
- Smoke: every burnt spot sends up big grey puffs for as long as it burns (and ~5 s after it goes out); they grow, fade and drift with `WIND` (px/s, default 7 to the right).
- Fire breath now sets a fighter it reaches alight (unless either side has a shield up), and only lights flammable, dry props in front of the mouth.
- Puddles: extinguisher water pools 55-115 px in front of the sprayer, sprinklers ±30 px under the head; puddles glint and dry after ~30 s. Anyone moving through one splashes.
- `slip` (1.4 s): feet shoot forward, arms windmill, lands on the back in the fall pose (follow with `getup`). `C.slip(id,t)`: place it where the fighter moves through a puddle.
- Sprinklers: `C.sprinkler(t,x,d=6)` and export `SPRINK:C.SPRINK`: a head on the shop front at x sprays down from t for d s, puts out props and fighters within 30 px (steam) and leaves a puddle. Timed by the choreography (not by heat) so the sound lines up.

### Fire alarm, wet footprints, heat shimmer
- Fire alarm: every sprinkler gets a red bell box 18 px to its right (`ax` to move it); from .5 s before the spray to its end the clapper shakes and a red strobe flashes. `C.sprinkler(t,x,d,{alarm:false})` for a silent one. Sound `alarm` (looped for the run).
- Wet footprints: after leaving a puddle a fighter leaves 8 prints (one per 4 px walked, alternating feet, fading out), drawn 2 px in front of the feet line so props and shoes don't hide them; they dry over 12 s.
- Heat shimmer: the air above burning props (and above a burning fighter's head) wobbles by 1 px row offsets, pixel-exact.

### Firefighters, fire hydrant, rain
- Firefighters: NPCs `fir` and `fi2` in SPECS (red helmet, tan turnout coat, belt). Extra people in a fight: `C.add(id,x,dir)` (start off-screen, then `go`), export `EXTRA:C.EXTRA`; fight_cap drives them like the fighters (no knockback, no contact solving).
- Fire hydrant: prop `hydrant` (12x16, red). `hoseup` (1.2 s): crouch at a hydrant within ~70 px and couple the hose (`hosec` key draws the hose from the hydrant's side outlet along the ground to the nozzle). `hosespray` (3 s, speed-scaled): braced stance, long arcing stream ~115 px (`hose` key) that puts out props and fighters and leaves a puddle 80-125 px ahead. `C.hoseUp(id,t)`, `C.hose(id,t,d,{hit:['vil']})` (hit: the soaked fighter sputters).
- Rain: `C.rain(t0,t1)` and export `RAIN:C.RAIN` switch the page's rain on and off: fires go out in ~2.5 s (steam), burning fighters in ~1 s, nothing catches or spreads while it rains, puddles slowly form. Sounds `hose` (the spray, lower and looped) and `rain` (ambience loop).

## Fire truck, carry rescue, burst hydrant
- `C.truck(t,x0,x1,{d,dir,lights})`: red engine eases in and parks; red/blue light bar at 6 Hz plus a faint screen wash; siren cue at t-.8 (siren.wav).
- `C.carry(carrier,receiver,t,{dirW,kb})` with `C.carrySpot(r)`: carrier `liftcarry`, receiver `liftedup` then both walk 90 px (`carrywalk`/`carried`).
- `lift` key: screen-space vertical raise applied AFTER rotation. Use it (not `hop`) on rotated/lying bodies; `hop` on a rotated body moves it sideways.
- `C.burst(t,x,d)`: hydrant cap pops, 10 px geyser with crown and mist, drawn in front of characters; douses within ~25 px and makes a puddle (burst.wav + hose loop).
- Demo: tools/fight_demo_rescue.js.

## Ambulance, stretcher, ladder climb
- `C.ambulance(t,x0,x1,{d,dir})`: white ambulance (red stripe and cross, red/white lights, faint wash), siren at t-.8; side door at `C.ambDoor()` opens at the returned time. `C.ambLeave(t,x2,{d})` shuts the door (door.wav) and drives off with the siren.
- `C.stretcher(m,m2,r,t)`: medic m pushes the empty wheeled stretcher from the door to r (lying, facing the ambulance side), both medics `stretcherlift`, r `ongurney` (lift 14), m2 `pushwalk`s it back (r `gurneyroll`, 27.5 px/s), r is loaded (hidden) at the door. NPCs `med`, `me2` (green paramedic jackets).
- `C.hide(id,t)`: hides an extra or a main fighter from t (loaded into a vehicle). `add(...,{show})` shows one.
- `C.ladder(f,t,{look})`: f takes the ground ladder off the fire truck roof (`ladderpick`), carries it 48 px overhead (`laddercarry`), raises it against the wall (`ladderraise`, clank.wav), climbs 40 px (`ladderup`, back view, `lift`), waves all-clear (`ladderlook`), climbs down (`ladderdown`) and turns round.
- Camera: `CAM:[[0,'wide',{x:120}]]` locks a staged scene on the whole street.
- `Choreo({x,dir:{vil:1}})` sets a starting facing.
- Demo: tools/fight_demo_ambulance.js.

## Police car, handcuffs, cheering crowd
- `C.police(t,x0,x1,{d,dir})`: black-and-white sedan, red/blue bar, faint wash, siren; rear door at `C.copDoor()` opens at the returned time. `C.copLeave(t,x2)` shuts the door and drives off.
- `C.standUp(r,t)`: getup from lying (keeps X in step). `C.X`/`C.DIR`: live positions for staging.
- `C.arrest(c,r,t)`: c stands behind r (`C.go(c,t,C.X[r]-16*C.DIR[r])` first); c `cuff`, r `cuffed` (hands behind the back, head down, cuffs drawn via the `cuffs` key), cuffs.wav click.
- `C.perpWalk(c,r,t)`: cuffed r `cuffwalk`s (25 px/s) to the rear door and is put in (hidden); c goes ahead to hold the door.
- `C.crowd(ids,t0,t1)`: each id alternates `cheer` (arms up, hops) and `clap`, staggered; looped crowd cheer sound. Officers NPCs `cop`, `co2`.
- Spacing: keep crowd members ~25 px apart or they merge into one shape.
- Demo: tools/fight_demo_police.js.

## Smooth entrances (all scenes)
- `go` no longer snaps (the old exponential chase started at ~600 px/s, so people seemed to teleport). Now: eased walk from where the row starts at natural speed (walk 40 px/s, run 80), smooth start and stop, sped up only as far as the next row requires.
- Extras shown with `add(...,{show})` fade in over .4 s; anyone hidden with `C.hide` fades out over the .4 s before. Page: `e.alpha`.
- Rule: never pop a character into place; give every entrance a walk from off-screen or a vehicle door.

## News van, interview, confetti, clue
- `C.newsVan(t,x0,x1,{dir})`: blue-and-white "TV" van, dish rises after parking. NPCs `rep` (reporter), `crw` (camera operator).
- `C.interview(rep,crw,subject,t,{ask,answer})`: reporter `micask` then `michold` (mic drawn in hand), subject `interview` (talking mouth + gestures, voice blips), camera op `tvcam` (shoulder camera, blinking REC). Keep the reporter ~34 px from the subject.
- `C.confetti(t,x,{n})`: burst that arcs, flutters, settles, then fades (popper.wav).
- `C.clue(t,x0,x1)`: an open handcuff skids into frame and glints - a Part 2 hook. Keep it clear of feet.
- Pose key `talk` (0/1) makes any move talk. Demo: tools/fight_demo_news.js.
- Turn beat (all scenes): when a character's facing flips outside a move, they pass through the front view for ~.13 s instead of mirroring instantly (page: e._turnT).
- Attention (all scenes): `C.look(t,x)` - idle or arrived characters face x for 2.5 s (with the turn beat). Vehicles arriving, bursts, confetti and clues call it automatically; call it yourself for any other loud moment.
- Startle (all scenes): idle bystanders (not the two fighters) flinch for ~.5 s after a loud hit (grade 3), burst, clash, slam or popper: hands up, mouth open, small hop.
- `C.pigeons(x1,x2,...)`: pigeons peck on the pavement, scatter when someone moves within ~22 px or a vehicle passes, glide back down later. Export PIGEONS:C.PIGEONS.

## Weather timeline (staged scenes)
- `C.weather(t,{rain,storm,snow,fog,leaves,flies,night})` switches the sky from t (missing = off); night rebuilds the background with lit windows and moon. Export WEATHER:C.WEATHER. Rain gets its ambience automatically (faded when it stops).
- Storm: darker sky veil, lightning bolts every 3-7 s with thunder (thunder.wav, rumble ~1 s after the flash). No camera shake (steady-camera rule) - removed the old lightning shake.
- Fog: now visible - a light veil plus drifting low banks.
- Use `C.rain` instead when the rain must put fires out. Demo: tools/fight_demo_weather.js.
- Umbrellas (all scenes): when it rains (not snow) bystanders open an umbrella ~.4-.9 s after it starts (staggered, each their own colour, drips off the rim) and close it when it stops. Fighters and anyone mid-move stay hands-free. Pose key `umb` (0-1 opening).
- Vehicle lights (all scenes): at night (half strength in storm or fog) every vehicle casts a headlight beam with a pool on the road ahead and a red tail glow. Demo: tools/fight_demo_night.js (night + rain arrest).
- Firelight (all scenes): burning props and people cast a warm flickering glow (additive), stronger at night.
- `C.lamps(x1,x2,...)`: green cast-iron street lamps; at night (dimmer in storm/fog) they flicker on one after another and pour a warm cone and pool of light onto the pavement and anyone under them. Export LAMPS:C.LAMPS.
- Time of day: `C.weather(t,{dusk:1})` warm-to-violet grade with lamps on; `{dawn:1}` soft peach-to-blue; `{night:1}` full night.
- Settling snow (all scenes): while it snows a white layer builds on the pavement (~8 s) and on lamp heads, walkers leave prints that fill back in, and it melts slowly after.
- Greetings: C.greet(a,b,t,'handshake'|'highfive') faces both; handshake at ~36 px apart (hands chest height), high-five ~38 px with clap sound. Gestures: wave, point (horizontal arm), nod, shrug.
- Walk/run lean (all scenes, automatic): during any go the body leans into the start (walk .07, run .16) and rocks back at the stop (smoothstep acceleration). Runs over 20 px kick up dust at the start and at the stop.
- Crowd life (automatic for extras): after 2 s idle they glance back, chat with an idle neighbour within 46 px (face + talk mouth), or point now and then; suppressed during look/startle. Parting: bystanders standing within 34 px of where a truck/ambulance/police car/news van parks shuffle aside as a group (spacing kept) .6 s before it arrives and drift back after it leaves. Demo: tools/fight_demo_crowd.js.
- Furniture: C.prop(k,x) places a page item (bench, trashcan, bike, hydrant, vending, chair...) on the back row (y -2) so walkers pass in front. C.sitOn(id,t,benchX,{seat:-11|11}) walks there and sits (row 'sit': front view, bob 10, knees eased by the page); any later go/idle stands them up smoothly. Demo: tools/fight_demo_bench.js.
- Knock-overs (automatic, all scenes): a trash can tips over (litter spills, rolls a little, clank) and a plant pot smashes (shards, soil pile, leaves; smash.wav) when someone is knocked back into it or falls on it (reach longer on the fall side). Force one with C.knock(t,x,side). Demo: tools/fight_demo_knock.js.
- Wet ground (automatic): rain soaks the pavement over ~4 s (darker + glossy streaks) and it dries ~25 s after rain stops; while wet the street mirrors buildings, lamps and vehicles (rippling reflection under the ground line). window.WET holds 0..1.
- Skid marks (automatic): fire truck, ambulance and police car brake hard in the last third of their arrival: a 22 px rubber streak grows behind each wheel on the pavement row (fades over 30 s) and skid.wav plays (page pushes it to window.SFXQ; fight_cap logs any SFXQ kind for the audio).
- Shop doors: C.enterDoor(id,t,doorX) walks to the door, faces it, the door swings open and they shrink into the doorway (page door clip), hidden while inside (AWAY windows); C.exitDoor(id,t,doorX) brings them back out facing camera. Street doors sit at x 41, 117, 196. C.pickClue(id,t): crouch, grab the dropped cuffs (they vanish from the ground at the grab), hold them up and frown (move pickclue). Demo: tools/fight_demo_shop.js. Also: props survive a night change in the weather timeline (setBG no longer wipes items).
- Camera shot lists for staged scenes: C.shot(t,type,opts) builds CAM. New types: 'two' {a,b} frames two named people (zoom fits their spacing, 1.3-2.2), 'push' {who|x,z0,z1,d>=3,from} a slow smoothstep push-in that continues from the current framing (not a cut). C.shot warns when a cut comes <10 s after the previous cut (steady-camera rule). Example: shop demo = wide -> push-in on the clue pickup -> two-shot when Fine comes out.
- Footfalls (automatic): every ~11 px of a walk (15 px of a run) a footfall fires; on wet ground (window.WET>.3) it splashes (ripple ring + droplets drawn over the feet), on dry ground only runs kick dust. Emitted by fight_cap from the go row (page gait never sees velocity in fight mode).
- Wind gusts: C.gust(t,dir) (pass GUSTS:C.GUSTS) - a newspaper sheet tumbles along the pavement (3 flip shapes, hops that die down, slows), fallen leaves skitter behind it in leaves/storm weather, gust.wav plays. Bench demo has two gusts.
- Night window spill (automatic): at night the lit window columns are found once in the background and projected as warm pools on the pavement (front layer, additive, faint flicker).
- Background traffic: C.traffic(t0,t1,{every}) (pass TRAFFIC:C.TRAFFIC) - sedans (~61 px, 7 colours, varied speed, alternating direction) pass on the far lane behind people, wheels turn, head/tail lights at night, soft pass whoosh; skips times when a staged vehicle arrives or leaves. Social demo uses it.
- Birds: C.birds(t,dir,n) (pass FLOCKS:C.FLOCKS) - a loose V of small birds crosses above the rooftops (light at night). Pigeons now scatter in fight mode too: speed is measured from position change (fight rows set x directly), runners flush them from 34 px, fast walkers from 22 px.
- Cyclist NPC: C.cyclist(id,t,x0,x1,{v}) (pass RIDERS:C.RIDERS) - rides on the back row (y -5, behind people) using the page ride pose (side view, seated, pedalling) with a bike item that follows; rings bell.wav as they pass mid-screen; hidden at the end. Items now draw flipped when it.flip is set.
- Balloons: C.balloons(id,n) makes id a balloon seller (fist raised by the shoulder, n balloons sway above the head on strings); C.balloonEscape(id,t,i) lets balloon i rise and drift away with its string trailing (holder looks). Pass BALLOONS:C.BALLOONS. Crowd demo: the chef sells balloons.
- More greetings: C.greet(a,b,t,'hug') (~24 px apart, arms around, two back pats with soft pat sound) and C.greet(a,b,t,'tiphat') (a touches the hat brim, b nods; any distance). Social demo: Fine tips his hat to Dot, Dot hugs Fine at the end. Fix: a rider's bike no longer sits clamped on screen before the ride (itemStep skips rider items).
- Phone call: C.phone(id,t,dur,{ring}) - optional ringtone 1.4 s before, the phone comes up by the jaw (pose key phone; drawn with a light rim so it reads on dark faces), talk blips for the call, hangs up (idle) at t+dur. Shop demo: Pip takes a call while Fine is inside.
- Coffee: C.buyCoffee(id,t,{door:117,inside}) (pass CUPS:C.CUPS) - in through the cafe door, out with a cup; afterwards, whenever not in a move, they hold it at the chest (steam wisps) and sip every ~5 s (cup to the mouth, head tips back), also while walking (no sip mid-walk). Shop demo: Fine buys a coffee while Pip is on the phone.
- Street grates: C.grate(x,{steam}) (pass GRATES:C.GRATES) - iron grate in the pavement; steam billows (12 soft puffs drifting with WIND) at night or in snow, or always with steam:1. Night demo has one.
- rainbow: abRainbow() behind buildings; auto after daytime rain stops (or window.RAINBOW=t / CH.RAINBOW); 22 s, fade in 3 s / out 5 s, arc r=262 centred below ground so the crest clears rooftops.
- neon signs: abNeon() front layer at night on the street: additive halo per shop sign + awning wash, gentle hum flicker; CLOCKS sign buzzes out briefly every ~6.3 s; window.NEONOFF=[a,b,c] forces signs dark. Lamp glow is now a widening cone + ground pool (was a flat box that read as a ghost).
- idle breathing: py rises ~1 world px per breath, rate 1.5-2.2 rad/s per character (from e.ph), +0.9 when the mood shakes (scared/angry); fades out with walk speed; I.nobr=1 disables. Blink variety: per-character base gap 1.6-3.2 s + random 0-2.6 s, 18% double blinks (0.3 s apart).
- post a letter: C.prop('mailbox',mx); C.postLetter(id,t,mx) walks to 17 px from the box, move postletter (1.8 s; pose key letter=envelope in the near hand, released at .5), MAILPOST slide into the slot, EV 'mail' (mail.wav). Pass MAILPOST:C.MAILPOST. Note: heldPos() is pixel-based; hand props on hN fractions should anchor to abHead + hN*13/14.
- dog walker: C.dog(owner,{col}) + C.bark(owner,t) (bark.wav); pass DOGS:C.DOGS. abDogs(): small dog leads 22 px ahead while the owner walks (measured speed), settles 17 px ahead at idle, trot legs, wagging tail, sniffs every ~5 s, bark lifts the head with yip marks; red leash from the owner's hand with sag. fight_cap no longer crashes when a character has no script rows (idles in place).
- summer: C.weather(t,{summer:1}) -> abSun() glow disc behind buildings, abHeat() road shimmer (rows below GY+6 shifted ±1 px in a travelling sine; uses putImageData so it ignores globalAlpha) + pale mirage band, abSummerGrade() warm .09 overlay. Daytime only.
- low-angle reveal: C.shot(t,'low',{who,z0:3,z1:1.8,d:3.5,lead}). Cut-in shot; ground pinned at the frame bottom (feet always visible), zoom eases legs -> towering figure with a low horizon, vignette .45. Steady: no tilt, no shake. Counts as a cut for the 10 s rule.
- pass behind: in a go row (>20 px), a walker eases into the back lane (y -4) while within ~22 px of a standing person and returns after (no walking through people). Demo fight_demo_summer.js: low reveal, dog walker, letter, traffic, birds.
- awning drips (rain, street): abAwningDrip() beads hang on each awning edge (GY-70); white 1x3 drips fall with gravity and splash at the pavement; distinct from the blue rain.
- time-of-day shadows: shadowK() feeds castShadow's skew/length: dusk long to one side [1.5,-.36], dawn the other [-1.5,-.36], summer noon short [-.15,-.09], default [-.5,-.17]; eased ~4%/frame on weather changes.
- neon in puddles: abNeonWet() (front layer, rows below GY) mirrors each sign as a wavering coloured streak scaled by WET and the sign's own flicker (neonF(n), shared with abNeon).
- bugs: abBugs() moths orbit the three lamp heads at night; on {dusk:1,summer:1} (without the flies preset) 14 fireflies drift low and blink.
- snow: footprints now use measured movement (fight mode has vx 0), last 30 s (max 160); abBreath() puffs a vapour cloud from each mouth every ~2.6-3.4 s in snow.
- blown hat: C.hatBlow(id,t,dir,back) -> gust + HATS entry; the sprite drops its hat (P.nohat) while a matching bowler lifts, tumbles, lands and rolls ~62 px downwind (returns the landing x). Set HATS[i].back to the pick-up time (go there, move pickclue, back = pick + .55). Demo fight_demo_breeze.js.
- idle poses: C.lean(id,t,x) (front view, slight lean back against the shop wall, back lane y -2), C.kerb(id,t,x) (seated squat on the kerb lip, y 6, hands on knees). Put the pose row after any go arrival time, or the go's own idle wins.
- sounds ready for later cycles: horn.wav (EV 'horn'), shopbell.wav (EV 'shopbell').
- shop bell: C.enterDoor/C.exitDoor (and buyCoffee) now ring shopbell.wav as the door opens (EV 'shopbell'). Shopkeeper wave skipped: the shop interior is not drawn.
- horn: C.honk(t,x) -> EV 'horn' (horn.wav) + a look at x; 'horn' counts as loud for STARTLE so bystanders flinch. Used in fight_demo_summer.js.
- traffic fix: background cars now drive on the road (wheels at GY+13) and draw in the front layer, so they pass in front of the pavement instead of along the shopfronts behind people.
- window shopping: C.windowShop(id,t,x,dur=3) walks to x, row 'window' (back view, back lane y -3, lean toward the glass, slow browse bob), then move 'point' and idle. Shop window centres on the street: ~19/63 (FINE PRINT), ~95/140 (CAFE), ~170/218 (CLOCKS).
- banana slip: item 'banana' (peel, 9x4); C.slipPeel(id,t,x) puts a peel at x, walks onto it, move slip (feet fly, lands on the back), getup straight after, ends standing at x-9*dir; EV 'slipfx' = short skid squeak + body thump. (C.slip is the older puddle slip for fights.)
- rolling ball: C.chaseBall(id,t,x0,x1) -> ROLLBALLS (pass ROLLBALLS:C.ROLLBALLS): a striped ball rolls x0->x1 with spin, ease-out and small hops (stop after ~|dx|/45 s), EV 'bounce' (bounce.wav x3, softer each); the kid startles, runs after it, picks it up (pickclue) and the ball is gone. Avoid x ~148 (newspaper box).
- over-the-shoulder (2D): C.shot(t,'ots',{a,b,z:1.9,k:.62}) - steady, ground in frame; a sits ~19% from the near edge, b just left/right of centre facing a. Raise k toward .76 to push a to the edge (partly cut) when the pair stands close (<30 px). Counts as a cut.
- ice cream cart: C.vendor(vx,sellerId) (seller stands behind the cart; cart drawn in the front layer like a counter, striped umbrella above head height) + C.iceCream(ids,t,exitX): customers queue right of the cart (slots vx+24+22i), the front one is served every 3 s (move takeitem), holds a cone (pose key cone; CONES map, licks every ~4 s) and walks off; the rest shuffle forward. Pass VENDOR:C.VENDOR, CONES:C.CONES. Chef id is 'che'.
- abDuskLamps: street lamps warm up at dusk (head, halo, cone) in the back layer.
- abLightSil: lightning frames flash characters as dark silhouettes.
- abCarSplash: traffic through puddles throws a spray; the nearest pedestrian flinches (EV splash).
- abShutters: C.shutter(n,t,down) rolls a corrugated shutter over shop n in 2.5 s (shutter.wav, first 2.7 s).
- XING / C.crossing(x,[[t0,t1]]), C.cross(id,t,tGreen,off), C.crossIn(id,t,off): zebra + walk signal; cars brake at the stop line on green (carX), pedestrians wait, look at the signal, then cross in depth ('cross' row: front view out, back view in, alternating feet); xbeep ticks while green.
- FEED / C.feedPigeons(id,t,benchX,dir,d,n): seated 'feed' row (quarter view, hand flicks every 1.6 s), crumbs arc to the ground, pigeons walk to the nearest crumb and peck fast, n more pigeons fly in (PIGEONS entries may be {x,at}).
- C.readPaper(id,t,benchX,d): seated 'read' row with an open newspaper (pose key paper, ptn page turn every 5 s), page.wav per turn.
- SWEEP / C.sweep(id,t,x1): 'sweep' row (bent forward, 1.2 s push strokes, steps only on the push), broom drawn hands-to-ground, ground leaves pushed ahead into a pile at x1; sweep.wav per stroke.
- camera 'dolly' {who,z}: lateral glide beside a walker, lead ~28% of half-width in the walking direction from measured motion, damping .08 (smooth start/stop, no shake).
- C.rainRamp([[t,k]...]) (RAINRAMP): rain intensity .3 drizzle / 1 rain / 2 downpour, smoothstep between keys; drop count, streak length, doubled sheets and grey wash scale with k; rain ambience gain follows the same keys ('rk' events).
- FOGBURN {t,d}: dawn fog, three drifting banks at parallax speeds (lowest across the pavement in front of people) plus a milky wash; burns off over d s with a warming tint.
- C.delivery(id,t,x0,doorX,x1) (DELIV, RIDERS): rider stops, steps off the bike, carries the parcel to the door, new move 'putdown' (pickup mirrored, hold box until .45) leaves it by the door, rings (back view, doorbell.wav), rides off.
- C.winWave(t,x,d,backId) (WINWAVE): a shopkeeper rises behind the glass nearest x (glass found from background pixels, jumping mullions), waves, sinks back; glass tint + glare over them; backId looks and waves back. Fixed move 'wave': hand now swings out in front of the head instead of over it.
- DRIFT [{t,dir,y}] plastic bag tumbling across the sky; KITE {id,t,c}: kite on a curved string from the holder's raised fist, rises over 2.5 s, sways, ribbon tail.
- REALISM PASS (director notes after cycle 70):
  - no moonwalking: a 'go' longer than 24 px (48 px for a fighter squared up) faces the way it walks, then turns to the row's facing on arrival;
  - officers/prisoners get into the police car with 'carin' (turn to the door, step up, duck in, door sound) instead of vanishing; C.carIn(id,t,x);
  - 'sit' is a three-quarter seated pose: hips onto the seat, feet planted forward (leg IK folds the knees), hands on the lap, .5 s settle; default street litter is removed from under props;
  - ladder: 100 px with rungs every 10 px (~30 cm), climber's hands stay inside the rails, top rung above the hands;
  - arm IK picks the elbow that hangs lower (gravity); front/back views keep both elbows outward and soften the flare (no chicken-wing / one-in-one-out elbows).
- abHangSign: café board on chains from a corner bracket (x 75-89), damped pendulum pushed by GUSTS / storm wind, creak.wav (SFXQ 'creak') on hard swings.
- idle fidgets: extras with nobody to chat with sometimes check a watch, stretch, yawn or sneeze (moves watch/stretch/yawn/sneeze; sneeze.wav).
- C.shareUmb(a,b,t,x1) (SHAREUMB): two walk together under a's umbrella, canopy shifted over b and 20% wider, b tucked in 9 px behind.
- C.copsBoard(c,c2,tl): both officers walk to their car doors and climb in (used by police + night demos). On-duty crews (cop/co2/med/fir) and busy rows never open auto-umbrellas.
- ELBOW FIX (director note): elbows only fold one way. Side / three-quarter views always use the anatomical bend (forearm folds forward, elbow points back/down, never hyperextended) - the earlier 'lower elbow' rule was wrong for raised arms. Front/back views put the elbow on the outside of the body, flare softened 30%.
- abWetRefl: on wet ground every character gets a rippling, squashed, depth-faded mirror image under the feet (alpha follows WET).

## Hold the door (cycle 75)
- `C.holdDoor(holder,guest,t,doorX)`: holder walks to the door side (doorX ∓ 13), row `[t,'holddoor',x,dir,doorX]` keeps that door open, quarter view turned to the door, near arm out flat on the leaf (hN [1.15,.3], reach 1.05), no fidgets, smiles once the guest arrives. Guest walks up, both look at each other, guest nods, enters (shop bell, AWAY); holder follows 1.6 s later. Returns the time the holder is inside.
- Demos using enter/hold must export `AWAY:C.AWAY`, or entered characters reappear in the doorway.

## Handshake and hug (cycle 76)
- `C.meet(a,b,t,'handshake'|'hug')`: both walk to the midpoint and stop face to face, handshake 24 px apart (hands meet in the middle), hug 13 px; both play the move together. EV 'grip' (soft palm, highfive at .07) or 'pat' (two back pats). Returns the end time.
- Hug move hands lowered to wrap the partner's back at chest height (hN [.75,.12], hF [.85,.05], reach 1.1); the old high hands read as cheering.

## OPEN/SHUT door card (cycle 77)
- `C.openSign(door 0..2, open0, [flip times])`, export `OPENSIGN:C.OPENSIGN`. Page `abOpenSign` draws a 19x7 card on the door glass (hidden while the door is open). On each flip the shopkeeper's dark shape fades in behind the glass, a hand turns the card (width squashes through edge-on, face swaps at half), then the card swings on its string and settles. Letters use `envTxt` (3x5 font). EV 'cardflip' = soft page + glass tap.

## Car parks, driver gets out (cycle 78)
- `C.parkCar(driver,t,x,dir,col)` (driver = an extra from C.add), export `PARK:C.PARK`. Page `abParked`: small sedan on the kerb lane (same baseline as the police car), eases in over 3 s with wheel spin slowing, brake lights glow while braking; front door opens (dark cabin + door slab), the driver fades in and climbs out ('carout' row, mirror of carin: small and raised -> full size on the kerb), steps clear, door shuts, indicators blink twice for the lock. EVs: door x2, carlock (chirp-chirp), carroll (soft tyre squeak). Returns the time the driver can walk off.

## Cloud shadows (cycle 79)
- Page `abCloudShad` (front layer, in abProps): on sunny days (FXS.summer, or demo key `CLOUDSHAD:{n,spd,a}`), n big soft cool-blue multiply blobs drift left to right across facades, pavement and people; off at night, in rain/storm/fog/snow and indoors. Defaults n 2, spd 5 px/s, a .22.

## Dusk windows switch on (cycle 80)
- Page `abDuskWin` (back layer, before abDuskLamps): with FXS.dusk on the street, window glass is found in the backdrop (blue glass pixels, flood-filled; parts >420 px or wider than 30 px are walls and skipped; panes within 4 px merge into one window). Each window switches on at its own time between 1.2 and 7.2 s after dusk starts: most fade up warm (.35 s); every third one is a fluorescent that stutters on cool white.

## FIX: carried legs dangle, straight elbows allowed (user notes)
- Fireman's carry ('carried' move): legs no longer stick out stiff. Moves must set feet with `fNt`/`fFt` (plain fN/fF are overwritten by the walk gait whenever the body is moving, which made the carried legs pedal and kick up). Carried keys now fold the knees so the shins hang over the carrier's front, swinging ±1.2 px opposite each step, and the arms sway with the steps.
- Elbows: resting arms hang almost straight (rest hand 17.8u / 17.4u of an 18.4u arm instead of 16.5u, which kept every idle arm bent ~50°). Front/back views no longer force an outward kink (.5u instead of 1.7u). Rule stays: an arm may be straight or fold forward (anatomical flexion), never bend backwards.

## Busker and coin tip (cycle 81)
- `C.busker(id,t0,t1)` + `C.tip(id,t,busker)`; export `BUSK:C.BUSK,TIPS:C.TIPS`. Page `abBusk`: acoustic guitar to scale (~30 px: two-bout body, sound hole, fretted neck rising to the far hand, headstock), strumming hand ticking over the sound hole at 1.6/s, open case with lid at the busker's feet (red felt, coins pile up per tip), small notes floating up. Row 'busk' (quarter view, far hand up the neck, bob to the beat); row 'tip' (reach out and down, flick at .35 s, smile). Tippers stand on the far side of the case so they never overlap the busker; the coin arcs from the hand into the case and glints.
- Audio: 'guitar' EV builds C-G-Am-F strums (D-DU-UDU, 96 bpm) by resampling one earshot nylon-guitar note per string with 12 ms string stagger; 'coin' = earshot coin/drop.

## Snowball fight (cycle 82)
- `C.snowball(a,b,t)`, export `SNOWBALLS:C.SNOWBALLS`. Move 'snowthrow' (1.8 s): squat and scoop with both hands at the ground, stand and pack at the chest, wind the throwing hand back and up, overhand release at .72 (t+1.3), follow through. Page `abSnowballs`: packed ball shows in the hand (heldPos) for .7 s, arcs to the target's chest (flight = distance/120 s, .25-.6), bursts into white powder (PD particles now take a colour `c`), leaves a white mark on the coat that fades over 2.5 s. Move 'snowhit' (.9 s): small flinch back, eyes squeezed, then a laugh.
- Audio: 'sbthrow' light swish, 'snowhit' = earshot step/powder (crunch peak .44 s).

## Dog shakes off water (cycle 83)
- `C.dogShake(owner,t)` on a `C.dog` dog. The coat reads wet (darker, `colWet`) from 3 s before; during the 1.3 s shake the body jitters side to side fast (amplitude swells and dies), fur puffs (body rises 1 px), and light-blue droplets fly off in arcs (coloured PD particles); afterwards the coat is dry again. Audio 'dogshake': two earshot cloth/flag flaps + a quiet water spray layer.

## Hot day: fan self, wipe brow (cycle 84)
- Moves 'fanself' (2 s: open hand flaps beside the face 7 times, heavy lids, open mouth) and 'wipebrow' (1.6 s: back of the wrist drags across the forehead, then flicks out and down; a few sweat drops fly off the hand at the flick).
- On summer days idle extras' fidgets switch to fanself / wipebrow / watch instead of stretch / yawn / sneeze.

## Perching sparrows (cycle 85)
- Demo key `PERCH:{n,t0,scare:[t..]}`. Page `abPerch`: perch spots are flat roof tops found in the backdrop (alpha scan per column, 7 px flat, 14 px apart) plus the lamp heads. Sparrows (~4 px, true scale) glide in one by one with an eased swoop, then hop, peck and turn round. Anyone moving faster than 35 px/s within 36 px of a bird (a runner), or a scare time, flushes every bird within 70 px: wing-flap sprites accelerate up and away; SFXQ 'flutter' at most once per second. They drift back 7-10 s later.
- Audio 'flutter': earshot recipe (cloth/flag pitched +9/+12 as rapid wingbeats + a short birdsong tail).

## Foreground framing with parallax (cycle 86)
- Demo key `FGFRAME:{x,kind:'post'|'sign'|'plant',par}`. Page `abFgFrame`, called in compose() after the scene in screen space: a dark, out-of-focus near object (lamp post with collars, hanging sign on a bracket, or leafy plant at the bottom edge) positioned at world x but sliding `par` (default 1.6) times faster than the street as the camera moves. Gives depth during dolly/pan shots with no shake; on a locked wide shot it is a static framing edge.
- Also fixed: summer idle fidgets gate on their own move durations.

## Stumble and recover (cycle 87)
- `C.stumble(id,t)` mid-walk: move 'stumble' (1.5 s, +10 px): toe catches (rear foot left behind), body pitches forward (ln .62, pitch .45) with arms flung out front and back, long catch step absorbs (bob 5), straightens, then an embarrassed hand to the back of the head with a grin. Feet use fNt/fFt so the walk gait can't override them. EVs: two 'scuff' (short kerb scrape).

## Tie a shoelace (cycle 88)
- Move 'tieshoe' (3.6 s, quarter view): drop onto one knee (bob 12, front foot planted forward fNt [7,0], rear knee down fFt [-8,-1]), lean over, both hands at the front foot making alternating loop motions (8 beats), pull the laces tight (hands spread wide), check, stand back up.

## Cane gait + natural walking arms (cycle 89)
- Cane: the tip no longer slides straight down from the hand. It swings past the hand (1.7x the hand's offset from the body), lifts with the far foot and plants as the hand moves back. Anyone whose SPECS include "cane" walks at 26 px/s instead of 40, which also shortens the stride.
- REALISM FIX (all demos): 'go' rows used to start from the punch guard, so every walker carried fists at the chin. Now only a fighter (ins/vil) squared up to a visible opponent within 90 px keeps the guard; everyone else walks with relaxed, naturally swinging arms.

## Texting walker nearly hits a post (cycle 90)
- `C.textWalk(id,t,postX,x1)`: 'go' rows take an options slot r[5] = {text:1} (phone low in both hands, head down, eyes lowered, 28 px/s; page draws the phone with a lit screen, which lights the face at night) and {avoid:x} (sidestep into the back lane, y -6, while passing within 16 px of x). The walker stops 7 px short of the post, plays the new 'startle' move (jolt back 4 px, eyes wide, hands up), then edges round it and carries on texting. Street lamp/sign posts stand near x 57, 114 and 226.
- FIX: heldPos() treated relative (hRel) hand targets as pixels, so things "in the hand" were drawn near the feet; it now converts arm-lengths from the shoulder (x scale per SPECS.s). Fixes the phone and the snowball in hand.

## Batch 6 street life (cycles 91-97)
- **Window cleaner** `C.cleanWindow(id,t,winX,dur)` + `WINCLEAN`: back to camera, near hand follows an S-pattern of 3 px squeegee passes; the soapy film (white wash + suds) is wiped away behind the blade, drip at each pass end, a sheen line on the fresh glass; squeak per pass.
- **Leaf whirl** `C.leafWhirl(t,x,dir)`: a gust lifts ~11 leaves into a widening spiral round someone's feet (back leaves darker), lets go, they flutter down downwind; dust puff at the base; rustle sound.
- **Reflection check** `C.preen(id,t,winX)`: walks to a shop window, leans in, both hands to the hat brim with a small side tug, nods; the glass shows a faint mirrored front-view ghost of them beside their back (page abPreenRefl).
- **Pass and trap** `C.passBall(a,b,t)`: side-foot pass (`ballpass`), b stops it under the sole (`balltrap`) as it arrives and passes it back; fast rolls (`fast:1` balls) skim without hops.
- **Hopscotch** `C.hopscotch(id,t,x,dir)` + `HOPSCOTCH`: pink chalk grid (1-2-3, 4|5, 6, 7|8, 9 loop), one-foot hops on singles (`hopone`), two-foot landings on doubles (`hoptwo`), turns in the loop and hops back.
- **Headlight sweep**: at night each TRAFFIC car throws a warm stretched light pool that slides along the facades ahead of it.
- **Awning ripple**: during a gust (or storm) the awning hems flap in a travelling wave (column resample of the drawn awning).
- **Cafe table** `C.cafeSit(id,t,x,dir,dur)` + `CAFESET`: bistro chair and a dark metal table (top at seated-elbow height, 23 px) with cup and saucer; every 6 s the sitter reaches, lifts, sips with the head tipped, lowers and sets the cup back (clink), hand returns to the lap. The cup shows on the table only while not in hand.
- **Skateboarder** `C.skate(id,t,x0,x1,{carve})`: rides a deck 4 px up (deck, kicked tail/nose, trucks, turning wheels), side stance with soft knees (`skateride`), back-foot pushes every 1.5 s (`skatepush`), coasts and leans out round a pedestrian at `carve`, passing just behind them; bystanders glance as they pass; rolling-wheels loop plus push scuffs.
- **Batch 6 showcase** `tools/fight_demo_batch6.js` (30 s): window cleaner, hopscotch, cafe table, stumble, reflection check, leaf whirl with awning ripple, ball pass and trap, skateboarder carving round Gramps. Helpers that walk someone into place (preen, cleanWindow, cafeSit, hopscotch) use Gramps' cane speed (26 px/s) so he never jumps on arrival.
