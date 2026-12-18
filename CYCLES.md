# Overnight improvement run (100 cycles)

Director's brief: run automatically, 100 cycles. Each cycle: check what exists (animation, add-ons, props, environment,
environment effects, weather, lighting, camera angle, interactions with objects and people). If something is wrong, fix it
first, then add the next improvement. Use a skill only if it is applicable and really needed.

Per cycle: implement in /tmp/vid/page.html (or tools), short test render, look at frames, copy page to
skills/fine-family-studio/assets/fine_family_pixel.html, append a line below, commit. Every ~10 cycles: re-render the demos,
regression (0 PAGEERR), rebuild the zip (/home/user/fine-family-studio.zip), send the latest video.

Working notes: render = `cd OUT && FF_PAGE=/tmp/vid/page.html node $R/tools/fight_cap.js . $R/tools/<demo>.js`;
camera for staged scenes `CAM:[[0,'wide',{x:120}]]`. Page backups /tmp/vid/page_pre_*.html.

## Backlog (take the top item; add new findings)
- [x] news demo (cycle 1)
- [x] turn beat (cycle 2)
- [x] look-at (cycle 3)
- [x] startle (cycle 4)
- [x] walk start/stop: small anticipation lean and settle at the end of a go
- [x] pigeons (cycle 6)
- [x] vehicle night lights (cycle 9)
- [x] firelight (cycle 11)
- [x] street lamps (cycle 12)
- [x] settling snow + fog (cycles 7, 14)
- [x] thunderstorm (cycle 7)
- [x] dusk and dawn (cycle 13)
- [x] umbrellas (cycle 8)
- [x] crowd: random idle variety (look around, chat, point), crowd parts for vehicles
- [x] props (bench, trash can, plant pot, bicycle, balloons done; mailbox in batch 2): bench sit, trash can knock-over, mailbox, bicycle, balloons, flower pots that break
- [x] interactions: pick up the handcuff clue, open shop door and step in, wave hello, handshake, high-five
- [x] camera: staged-scene shot lists (two-shot for interview, slow push-in on a reveal), within the steady-camera rules
- [x] puddle reflections of vehicles and lights
- [x] dust puffs on running starts and hard stops (done); skid marks on vehicle braking
- [x] wet-ground sheen after rain, drying over time

## Done
- cycle 0: smooth `go` (eased walk at natural speed, sped up only when the next action needs it) and .4 s fades for show/hide, for every scene.
- cycle 1: news van, interview (mic, shoulder camera), confetti that fades after settling, handcuff end hook; fixed a capture hang from an inline comment; reporter spacing.
- cycle 2: turn beat - facing flips pass through the front view (~4 frames); regression of all demos started.
- cycle 3: attention - bystanders face sirens, arrivals, bursts, confetti and clues for 2.5 s; reporter lowers the mic after the interview.
- cycle 4: startle - bystanders flinch at loud hits, bursts, clashes, slams.
- cycle 5: regression of all 12 demos + the 30 s fight: 0 errors, strikes within 2.4 px after the eased go; fixed the default fight_cap run (exported Choreo function could not cross into the page).
- cycle 6: pigeons that peck, scatter from people and vehicles, and land again.
- cycle 7: weather timeline for staged scenes (rain, storm, snow, fog, leaves, night); storm sky veil + thunder audio; fog made visible; removed lightning camera shake.
- cycle 8: bystanders open umbrellas in the rain (staggered, coloured, dripping).
- cycle 9: headlight beams, road pools and tail glow for all vehicles at night/storm/fog; night-rain arrest demo.
- cycle 10: checkpoint - re-rendered news demo with cycles 1-9, night demo muxed, zip rebuilt.
- cycle 11: firelight glow from burning props and people.
- cycle 12: street lamps with flicker-on, light cones and pools.
- cycle 13: dusk and dawn grades in the weather timeline; lamps on at dusk.
- cycle 14: snow settles on the pavement and lamps, footprints in snow, melts after.
- cycle 15: social gestures and greetings (wave, handshake, high-five, point, nod, shrug)
- cycle 16: walk/run start lean and stop settle; dust puffs on run start and stop (all scenes)
- cycle 17: crowd idle life (glance, chat, point) and group parting for vehicles; demo fight_demo_crowd.js
- cycle 18: furniture props in staged scenes (C.prop), bench sitting (C.sitOn / row sit), two-seat bench
- cycle 19: trash can knock-over and plant pot smash (auto on falls/knockback, C.knock), smash.wav from earshot
- cycle 20: CHECKPOINT - regression 20/20 demos err=0, main fight strikes within 2.4 px; wet-ground sheen + street reflections that dry after rain
- cycle 21: vehicle skid marks + screech (earshot recipe), generic window.SFXQ sound queue
- cycle 22: shop door enter/exit (door clip), clue pickup (pickclue move), AWAY windows; fixed props vanishing on weather night change
- cycle 23: staged-scene shot lists (C.shot), two-shot of named pair, slow push-in, 10 s cut rule check

## Backlog batch 2 (added at cycle 24)
- [x] footsteps splash on wet ground (rain), dust on dry
- [x] wind gusts (paper + leaves; awnings are baked into the background, skipped): newspaper sheet tumbling along the pavement, awnings flutter
- [x] shop windows glow at night and spill light onto the pavement
- [x] background traffic: cars pass on the road now and then (no sound spam)
- [x] birds: a flock crosses the sky; pigeons scatter when someone runs through
- [x] bicycle: an NPC cyclist rides by (ring bell)
- [x] balloons: balloon seller; one balloon escapes and floats up
- [x] mailbox: post a letter interaction
- [x] hug and pat-on-back greetings; tip the hat
- [x] phone call interaction (phone to ear, talk blips)
- [x] coffee: buy at the cafe door, sip while idle
- [x] steam from a manhole/grate on cold or night scenes
- [x] rainbow after rain clears
- [x] heat haze / bright summer light preset
- [x] neon sign flicker at night
- [x] idle breathing and blink variety per character
- [x] low-angle hero shot on a reveal (steady, no tilt)
- [x] dog-walker NPC with a small dog
- cycle 24: footfall splashes on wet ground (ripple + droplets, front layer), dust on dry runs; backlog batch 2 added
- cycle 25: wind gusts with tumbling newspaper and skittering leaves (C.gust), gust.wav from earshot
- cycle 26: warm window light spills onto the pavement at night (auto-detected lit windows)
- cycle 27: background traffic on the far lane (C.traffic), auto-avoids staged vehicles
- cycle 28: sky flocks (C.birds); fixed pigeons never scattering in fight mode (measured speed)
- cycle 29: cyclist NPC (row ride, bike item follows, bell from earshot), rides behind people
- cycle 30: balloon seller and escaping balloon
- cycle 31: hug with back pats, tip of the hat; fixed bike item clamped on screen before a ride
- cycle 32: phone call interaction (phonecall move, phone sprite, ring.wav, talk blips)
- cycle 33: buy coffee at the cafe door, hold + sip while idle (pose key cup)
- checkpoint after cycle 33: regression 22/22 err=0 (shop/social re-run on current page), zip rebuilt, street_life_demo2.mp4 sent
- cycle 34: street grate with night/snow steam (C.grate)
- cycle 35: rainbow after daytime rain clears (big arc behind buildings)
- cycle 36: neon sign glow + flicker; fixed boxy lamp glow ghost (now a light cone)
- cycle 37: idle breathing (per-character rate) + blink variety with double blinks
- cycle 38: post a letter (move, envelope prop, slot slide, mail.wav)
- cycle 39: dog walker NPC (dog, leash, wag, sniff, bark); fix crash for characters without rows
- cycle 40: summer preset (sun glow, road heat shimmer, warm grade)
- cycle 41: low-angle reveal camera type 'low'
- cycle 42: checkpoint - summer demo; walkers pass behind standing people (back lane) instead of through them

## Backlog batch 3 (added at cycle 42)
- [x] umbrella open/close interaction when rain starts/stops (already in fight_cap: bystanders open ~.4-.9 s after rain starts)
- [x] shop awning drip line in rain (drops falling from awning edges)
- [x] street vendor cart (ice cream in summer) with a queue
- [x] kids chasing a rolling ball (the ball prop rolls, kid runs after it)
- [x] door bell jingle + shopkeeper wave when someone enters a shop (bell only; interior not drawn)
- [x] shadows: soft contact shadows lengthen and lean with time of day (dawn/dusk)
- [x] puddle reflections of neon signs at night in rain
- [x] wind: hats can blow off in a strong gust and be chased
- [x] sit on the kerb / lean on a wall idle poses
- [x] slip on a wet floor/banana (fall + getup comic beat)
- [x] window shopping: stop, look into a shop window, point
- [x] car horn + pedestrian startle when crossing the road
- [x] over-the-shoulder conversation framing between two people (steady)
- [x] fireflies at dusk in summer, moths around lamps at night
- [x] snow: footprints that stay in the snow, breath vapour puffs
- cycle 43: awning drip lines in rain
- cycle 44: time-of-day shadows (dusk/dawn long and leaning, summer short)
- cycle 45: neon reflections on the wet street at night
- cycle 46: moths round the lamps at night, fireflies on summer dusks
- cycle 47: snow footprints fixed for fight mode + breath vapour puffs
- cycle 48: blown-off hat (tumbles, lands, chase and pick up) + breeze demo
- cycle 49: lean on wall / sit on kerb idle poses; regression after cycle 42 all 20 demos err=0
- cycle 50: shop door bell on enter/exit
- cycle 51: car horn with bystander startle; fixed traffic driving on the pavement (now on the road, front layer)
- cycle 52: window shopping (browse with back view, then point)
- cycle 53: banana-peel slip comic beat (C.slipPeel)
- cycle 54: kid chases a rolling ball (C.chaseBall), bounce.wav
- cycle 55: over-the-shoulder conversation camera type 'ots'
- cycle 56: ice cream cart with a served queue and cones
- cycle 56 checkpoint: fight_demo_park.js (cart queue, ball chase, banana slip, horn, OTS chat); regression started

- cycle 57: street lamps warm up at dusk (head, halo, cone, flicker)
- cycle 58: lightning silhouettes (characters go dark on the flash)
- cycle 59: car splash through puddles with a pedestrian flinch + splash sound
- cycle 60: shop shutters roll down/up (C.shutter, shutter.wav); regression 22/22 err=0

- cycle 61: pedestrian crossing with walk signal, cars stop on green, depth crossing row
- cycle 62: Gramps feeds pigeons from the bench (crumb arcs, birds gather and peck, arrivals fly in)
- cycle 63: newspaper reading on the bench with page turns
- cycle 64: sweeper NPC pushing leaves into a pile
- cycle 65: lateral dolly camera with walking-direction lead
- cycle 66: rain intensity ramps (drizzle to downpour) with matching rain sound
- cycle 67: dawn fog banks drifting and burning off
- cycle 68: delivery cyclist leaves a parcel at a door and rings; new move putdown
- cycle 69: wave from a shop window (and wave back); wave move fixed so the hand clears the head
- cycle 70: kite flyer and drifting plastic bag
- realism pass: no backwards walking, police get into the car, three-quarter seated pose, realistic ladder climb, natural elbow bending
## Backlog batch 4 (added at cycle 56)
- [x] street lamps switch on at dusk with a warm-up flicker
- [x] lightning: flash lights the street, people become silhouettes for a frame, delayed thunder
- [x] car splashes through a puddle and soaks a pedestrian (who reacts)
- [x] shop shutters roll down at night, up in the morning
- [x] traffic light at the crossing: pedestrians wait for green, then cross
- [x] grandpa feeds pigeons (throws crumbs, pigeons gather and peck)
- [x] reading a newspaper on the bench (open paper, page turn)
- [x] sweeper NPC with a broom pushing leaves into a pile
- [x] camera: slow lateral dolly tracking a walker (steady, no shake)
- [x] rain intensity ramps drizzle -> downpour -> drizzle with matching sound
- [x] dawn fog layers drifting across the street, burning off
- [x] delivery cyclist drops a parcel at a door and rings
- [x] someone waves from an upstairs/shop window
- [x] kite/plastic bag drifting high in the wind
- [x] shop sign swings/creaks in a gust
- cycle 71: hanging café sign swings in gusts and creaks
- cycle 72: idle fidgets (watch, stretch, yawn, sneeze)
- cycle 73: shared umbrella walk; regression 22/22 err=0 (after realism pass)
- elbow fix: anatomical single-direction elbow bend in side views, outward in front/back views
- cycle 74: character reflections on wet ground

- cycle 75: hold the door open - C.holdDoor + 'holddoor' row (door kept open, arm on the leaf, guest nods, both go in)
- cycle 76: handshake and hug - C.meet helper, spacing per greeting, hug arms wrap the back, grip/pat sounds
- cycle 77: shopkeeper flips the OPEN/SHUT card - abOpenSign, C.openSign, cardflip sound
- cycle 78: car parks, driver climbs out, door shuts, blinkers lock - abParked, carout row, C.parkCar
- cycle 79: cloud shadows drift over the street on sunny days - abCloudShad, CLOUDSHAD key
- cycle 80: window lights switch on one by one at dusk (warm fade or stuttering fluorescent) - abDuskWin
- cycle 81: busker with guitar and open case, passers-by tip coins - abBusk, busk/tip rows, strummed chords from one earshot note
- cycle 82: snowball scoop-pack-throw, powder burst, coat mark, flinch and laugh - C.snowball, abSnowballs
- cycle 83: dog shakes off rain - wet coat, shake jitter, droplet spray, C.dogShake
- cycle 84: hot day fanning and brow wiping (moves + summer idle fidgets, sweat flick)
- cycle 85: sparrows land on roofline/lamp heads, hop and peck, flush when someone runs past - abPerch
- cycle 86: foreground framing element (post/sign/plant) with parallax, soft focus - abFgFrame
- cycle 87: stumble on the kerb and recover - C.stumble, stumble move
- cycle 88: kneel and tie a shoelace - tieshoe move
- cycle 89: cane gait (tip plants and swings, slower shorter steps) + walkers no longer hold a fighting guard
- cycle 90: texting walker startles at a lamp post and sidesteps it; heldPos fix for relative hands
- cycle 91: window cleaner squeegees a soapy shop window clean (S-pattern passes, drips, squeak)
- cycle 92: leaf whirl - gust spirals leaves up round the feet then drops them downwind (rustle)
- cycle 93: checks reflection in a shop window, straightens hat (mirrored front-view ghost in the glass)
- cycle 94: ball pass, trapped under the sole, passed back (ballpass/balltrap moves, fast rolls)
- cycle 95: hopscotch chalk grid + child hopping it there and back (hopone/hoptwo)
- cycle 96: night headlight pools sweep along the facades
- cycle 97: awnings flap and ripple in gusts and storms
- regression after cycle 90 (walking arms + heldPos): 24/24 demos err=0

- cycle 98: cafe table - sit, reach, sip, set the cup down with a clink (bistro set prop)

- cycle 99: skateboarder rolls by, pushes off, carves round a pedestrian (deck prop, ride/push moves, wheel loop)

- cycle 100: batch 6 showcase demo (fight_demo_batch6.js), cane-speed fix in walk-in helpers, cloth sound mapped; final regression of all 25 demos, package rebuilt

## Backlog batch 5 (added after cycle 70)
- [x] idle variety: check watch, stretch, yawn, sneeze while waiting
- [x] two people share an umbrella and walk together in the rain
- [x] character reflections in puddles on wet ground
- [x] hold the door open for someone (polite nod)
- [x] handshake and hug interactions
- [x] shopkeeper flips the OPEN/CLOSED sign
- [x] car parks at the kerb, driver gets out, door shuts, lights blink locked
- [x] cloud shadows drifting over the street on sunny days
- [x] upstairs/shop window lights switch on one by one at dusk
- [x] busker playing guitar, passer-by drops a coin
- [x] snowball throw and hit reaction in snow
- [x] dog shakes off water after rain
- [x] hot day: fan self, wipe brow
- [x] newspaper sheet blown along the pavement in a gust (already in abGusts)
- [x] birds land on the roofline / lamp and take off when startled
- [x] camera: foreground framing element (lamp post / sign edge) with slow parallax

## Backlog batch 6 (cycles 87-100)
- [x] stumble on the kerb and catch balance
- [x] kneel and tie a shoelace
- [x] walk with a cane (elderly gait, cane plants every other step)
- [x] texting while walking, nearly bumps a lamp post, sidesteps
- [x] window cleaner squeegees a shop window (streaks wiped clean)
- [x] leaf whirl around feet in an autumn gust
- [x] check reflection in a shop window, straighten hat
- [x] rolling ball stopped by a foot and kicked back
- [x] hopscotch chalk grid and a child hopping it
- [x] night headlights sweep across the facades
- [x] awning flaps and ripples in gusts
- [x] cafe table: sit, sip, cup down with a clink
- [x] skateboarder rolls by, pushes off, carves round a pedestrian
- [x] final pass: regression, showcase demo of batch 6, package
