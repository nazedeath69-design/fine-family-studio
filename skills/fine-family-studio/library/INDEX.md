# Asset Library Index (generated; edit catalog.json, then run: python3 tools/library.py index)


## Audio

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Ambience set (storm, rain, kitchen, living room, wind, birds after rain, playground) | audio | built | ambience, weather, room | assets/music/amb_*.mp3, all CC0 |
| Climax anthem | audio | built | music, climax, finisher | assets/music/climax_anthem.mp3, SondreDrakensson CC BY |
| Family theme (warm piano) | audio | built | music, family, theme, warm | assets/music/family_theme.mp3, tyops CC BY; earshot: warm piano z+3.4 |
| Heroic battle score | audio | built | music, fight, heroic, orchestral | assets/music/battle_heroic.mp3, Blaesing CC BY, 183 s |
| Krell theme (dark, tense) | audio | built | music, villain, threat | assets/music/krell_theme.mp3, PatrickLieberkind CC BY |
| One Turn SFX set (25 real recordings) | audio | built | sfx, foley, meme, anime | assets/sfx/p1/: steps, keeper march, pigeons, bell, ice, splash, camera flash, meme_scratch/bonk/trombone, anime_menace/riser |
| Sad piano (short + long) | audio | built | music, sad, piano | assets/music/sad_piano.mp3 + sad_piano_long.mp3 |
| Sky choir pad | audio | built | music, wonder, choir, sky | assets/music/sky_choir.mp3 CC0 |

## Building

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Clock Tower (Last Bell) | building/landmark | built | time, bell, villain-lair, climax | Tall stone tower, giant clock face, bell. Midnight deadline. Used for Tock storyline. |
| Fine Family House | building/home | planned | home, family, door | Home base for family scenes. |
| Iron gate + square wall | building | built | one turn, gate, iron, wall, square | window.GATE={x,open:[[t,v]..],hits:[t..]}: stone posts with brass caps, two 15 px iron leaves swinging toward camera (foreshortened), low stone wall either side, leaves rattle on hits; sfx gclang/gcreak |
| Lighthouse | building/landmark | planned | harbor, beam | Beam is drawn in the harbor night scene; tower sprite not yet separate. |
| Low rooftop + awning | building | built | one turn, roof, awning, brick | window.ROOF={x,w,h}: brick shopfront with cornice, window, door and a striped scalloped awning; STAND [{who,t0,t1}] stands someone on the roof (STANDY) and drops them after t1 |
| Plaza fountain | building | built | one turn, fountain, water, plaza | window.FOUNTAIN={x,w,cx,crack,burst,inside:[[t0,t1]]}: stone basin + pedestal, falling water; crack lines from cx, burst = 40 px water column + spray + spreading puddle; front wall redrawn over a body inside; sfx fcrack/fburst |
| Town hall facade | building | built | one turn, town hall, pillars, steps | window.HALL={x,w,dust:[[t,pillar]]}: sandstone facade, pediment with brass emblem, 4 columns, double door, two window rows, 3 walkable steps (STANDY); pillar hit = stone dust + chips + a lasting crack; sfx pillar |

## Character

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Brick | character/main | built | friend, mesomorph, tank | Tall, V-taper (vt .7, s 1.1). Yellow hard hat, orange vest. Strong, gentle, protector. |
| Chef | character/npc | built | food, endomorph | Round, strong (fat .75, mus .45, s .96). |
| Clerk | character/npc | built | office, ectomorph | Thin (th .3). |
| Dot | character/main | built | friend, ecto-meso | Hooded, light V-taper (vt .6). Dark skin, amber eyes. Loyal, witty. |
| Firefighters (2 NPCs) | character | built | npc, fire, rescue | red helmet, tan turnout coat; SPECS fir and fi2; hoseup/hosespray moves |
| Gramps Otto | character/main | built | family, elder, ectomorph | Thin, slightly short (th .35, s .95). White hair and mustache, flat cap. Wise, gravelly. |
| Guard | character/npc | built | security, mesomorph | Tall, V-taper (vt .6, s 1.07). |
| Inspector Fine | character/main | built | hero, mesomorph, sleeper-build, detective | Black bowler hat, red bow tie, monocle. Hidden lean muscular build under clothes, tall (s 1.05). Calm, precise, quietly strong. |
| Keepers (kp1-kp4) | character | built | one turn, keeper, robot, brass, krell | 1.15x biped brass robots: face plate, teal lantern eye, mouth grille, black elbow joints, lantern-finial helm; 30 px/s stiff march; lantern beam cone C.beam (teal .25, sweeps); C.scrap falls apart into brass pieces + the lantern rolls (clank) |
| Mayor | character/npc | built | authority, endomorph | Largest build (fat 1, mus .25, s .97). |
| Mina | character/main | built | family, ectomorph | Slim, slightly short (th .12, s .94). Sharp, quick, protective of Pip. |
| Paramedics | character | built | npc, medic, ambulance | med and me2, green jackets |
| Pilot | character/npc | built | aviation | Slim (th .1, s 1.03). |
| Pip | character/main | built | family, child, ectomorph | Smallest, thin. Beanie with propeller. Curious, child voice. |
| Police officers | character | built | npc, police, officer | cop and co2, navy uniforms, peaked caps |
| Reporter and camera operator | character | built | npc, reporter, camera, news | rep with mic, crw with shoulder camera and REC light |
| Sailor | character/npc | built | harbor, endo-meso | Stocky, strong (fat .35, mus .65). |
| Student | character/npc | built | school, ectomorph | Slim (th .15). |
| Tourist | character/npc | built | comedy, endo-meso | Soft and sturdy (fat .5, mus .35). |
| Warden Tock | character/villain | built | time, clock, menace, mesomorph | Tall (s 1.14), very strong (mus .9), violet-grey skin, red eyes, dark coat, top hat. Cold, patient, speaks in clock puns. |
| Young Fine (yfi) | character | built | fine, young, child, flashback | SPECS.yfi: Pip-sized, Fine palette, small bowler, bow tie |
| Young Gramps (ygr) | character | built | gramps, young, flashback | SPECS.ygr: dark hair, flat cap, no cane |

## Daily

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Fire hydrant | daily | built | street, fire, water | 12x16 red prop; feeds the firefighters' hose |

## Daily-Item

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Ball | daily-item | built | play |  |
| Book | daily-item | built | reading |  |
| Coffee | daily-item | built | drink, hand-held | White cup, brown coffee, handle. |
| Flower | daily-item | built | gift, nature |  |
| Paper | daily-item | built | document, hand-held | Printed sheet with chart block. |
| Phone | daily-item | built | tech, hand-held | Dark phone, blue screen. |
| Sandwich | daily-item | built | food |  |
| Umbrella | daily-item | built | weather, rain, open/closed | Red umbrella, open and closed forms. |

## Effect

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Bell sound ring | effect | built | one turn, bell, ring, tower | C.bell(t,x,y): real tower bell strike (k_bell) + white ring radius 10->140 px over .8 s |
| Camera flash strobe + snap move | effect | built | one turn, mina, camera, flash | C.flash(id,t): move 'snap' raises a small camera to the eye (hold:'cam'), full-screen white .25/.16/.08 over 3 frames, real shutter click |
| Cheering crowd | effect | built | crowd, cheer, clap, celebration | any NPCs alternating cheer/clap, staggered, crowd sound |
| Confetti burst | effect | built | confetti, celebration, party | arcs, flutters, settles, fades |
| Costume damage flags | effect | built | dent, scorch, bandage, sling, paperhat, badge | x flags dent/scorch/bandage/sling/cbadge/bbadge, hat paperhat; CH.SPECX at start, CH.DAMAGE [[t,id,flag or key:value]] over time |
| Fused fire+gravity beam | effect | built | one turn, fused, beam, gauntlet, krell | C.fused(who,tgt,t0,dur,{adapt}) -> window.KFUSED: 7 px beam of scrolling red/violet bands with a white core and impact flare; adapt=bends around him in two streams; sfx kfused |
| Gauntlet core timeline | effect | built | one turn, gauntlet, core, swap, frost, lightning | C.cores([[t,0xhex],...]): 2 s white glow (bracer whitens + halo) centred on each swap, then the new core colour drives aura/blasts; crystalline hum |
| Gauntlet shatter | effect | built | gauntlet, shatter, shards, gems, gutter | window.GSHATTER {who,t}: flash ring, 6 brass shards bounce and settle, 4 core gems roll, one into the gutter; DAMAGE '-gauntlet' removes it; SFX gshatter |
| Gold adaptation ring | effect | built | one turn, adapt, ring, click | ffd75e 2 px ring, radius 8->40 px over .35 s, tick mark circles once (backwards if back), fades .3 s, gold outline on the wearer 1 s; small ring when an adapted hit breaks (blast/laser res:'adapt') |
| Gravity core wave + lift | effect | built | one turn, gravity, gauntlet, core, float, krell | C.grav(who,tgt,t0,{adapt}) -> window.KGRAV: violet arcs travel 0.35 s then press the target down (ground rings, motes); C.lift(id,[[t,y]..],{by}) floats someone with a violet glow; idle: pebbles hover around Krell; sfx kgrav/kfloat |
| Krell visor projection | effect | built | one turn, krell, projection, dying world | C.proj(who,t0,t1): 70x40 flickering teal panel in front of him: their sky with a crack, a tiny city whose windows go out, scanlines |
| Krell visor scan + HUD | effect | built | one turn, krell, visor, scan, hud | C.scan(who,tgt,t,{dur,jam}): 1 px teal scan line sweeps the target over .6 s with a faint wedge from the visor, reticle brackets, 40x24 HUD typed in an invented alphabet + bar graph; static noise + broken beeps while jammed; real device ping |
| Lightning core bolt | effect | built | one turn, lightning, gauntlet, core, krell | C.bolt(who,tgt,t0,dur,{adapt}) -> window.KBOLT: jagged yellow-white bolt from the gauntlet palm (re-forks 24x/s, flickers), body crackles on the target; adapt=splits around him into the ground; idle crackle on the gauntlet while the core is active; sfx kbolt (zap crackle + thunder tail) |
| Memory vignette | effect | built | memory, flashback, warm, oval | window.MEMORY=[[t0,t1]] warm multiply tint + cream oval edge, .35 s fades |
| Mood tints | effect/mood | built | neutral, happy, sad, angry, scared, embarrassed, sleepy, love, sick, surprised, confused, excited | Body tint per mood. |
| Portal-light constellation | effect | built | stars, lights, portal, cells, sky | window.STARS {x,y,w,h,t0,dur,n}: 1 light doubles like cells to n over dur, children drift off parents; SFX stars |
| Sky crack + light stairs | effect | built | one turn, sky, crack, stairs, portal | C.sky(x,y,t0,{w,h,dir,t1}): teal/white crack opens over 1.2 s behind the rooftops; 10 light steps 14x3 fold down one per .08 s in front; t1 reverses; C.descend(id,t0,t1) walks someone down the steps (hidden until t0) |
| Sky scar | effect | built | sky, crack, scar, seal | sealed SKYCRACK leaves a pale scar line (SKYCRACK.steps=0 = crack without light stairs) |
| Street pigeons | effect | built | birds, pigeons, street, ambient | peck, scatter from movement and vehicles, land again |
| Viewfinder overlay | effect | built | viewfinder, camera, pov, overlay | window.VIEWFINDER=[[t0,t1]] corner brackets, centre cross, blinking REC dot |
| Weather and effects set | effect | built | rain, storm, snow, fog, leaves, fireflies, campfire, smoke, birds, sun rays | Built-in toggles. Flash, shockwave and hit-stop are used in test-run sequences. |

## Environment

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Briefing Room | environment/indoor | built | office, meeting | Indoor meeting space. |
| Harbor | environment/outdoor | built | water, boats, day, night, lighthouse-beam | Animated water glints, gulls, night lighthouse beam. |
| Street | environment/outdoor | built | city, day, night | Day with clouds, night with stars and moon. |
| Street depth and lighting | environment/look | built | haze, shadows, glow, cracks | Far haze layer, building cast shadows, night window and lamp glow, pavement joints, cracks, drains. |

## Environments

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Airport | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Bank | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Bathroom | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Bedroom | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Classroom | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Diner | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Garage | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Gas station | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Hospital | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Kitchen | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Library | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Living room | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Office | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Park | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Suburb | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Subway | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |
| Supermarket | environments/america | built | place, american, day-night | Pre-furnished via LOCLAY, day and night. |

## Hat

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Crown-helm | hat | built | krell, crown, helmet | hat:'crownhelm' brass helmet, 3 points (centre tallest), teal visor band |

## Interaction

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Hand-to-hand prop pass | interaction | built | give, hand, watch | CH.REACH hand poses + window.GIVE [{k,from,to,t0,t1}] |
| Held small props | interaction | built | hold, item, hand | window.HOLDS=[{who,k,t0,t1}] drawn at heldPos |

## Item

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Compass | item | built | compass, needle, held | regI compass 5x5; needle spins in abHolds |
| Dropped scorched coat | item | built | coat, burnt, smoke, ground | window.GPROPS [{k:'coat',x,t}] heap with ember + smoke |
| Magnifying glass | item | built | magnifier, detective, held | regI magnifier 5x8 |
| Pocket watch (Fine) | item | built | one turn, watch, gold, click | gold e8c25a; in hand via pose hold:'watch' (move 'click', CLICK at k=.5) with chain to the vest; on the vest chain when window.WATCHON (demo WATCH:1); 4x insert shot via C.insert (rain, ticks, CLICK, second hand runs backwards) |
| Slingshot | item | built | slingshot, pip, held | regI slingshot 5x6, drawn 1.5x; hold with window.HOLDS |
| White napkin flag | item | built | flag, surrender, napkin, held | regI napkinflag 8x14 |

## Items

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| backpack | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| bat | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| blender | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| burger | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| cake | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| clock | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| donut | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| flashlight | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| football | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| grocerybag | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| hammer | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| helmet | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| kettle | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| keys | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| lamp | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| laptop | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| microwave | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| mug | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| pan | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| pizza | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| radio | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| remote | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| soda | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| suitcase | items/daily | built | item, held, travel | Carried item; loose items in a place layout use a fourth value of 1. |
| toaster | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| trophy | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |
| wrench | items/daily | built | item, held, american | Carried and used by the cast (default use: hold and look). |

## Move

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Gauntlet cast pose | move | built | one turn, cast, pose, gauntlet | MOVES.gcast d 1.2: wind-up, open-palm thrust at .3, held to .85; core helpers time it so the thrust lands on the effect and the palm holds through it |

## Prop

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Crate | prop | built | wood, box, push, pull | 22x24 wooden crate for push and pull |
| Door (closed/open) | prop | built | door, entrance, interior | 30x62 framed door; door and dooropen states |
| Fire truck ground ladder | prop | built | ladder, climb, fire truck | taken off the truck roof, carried overhead, raised face-on against a wall, climbed |
| Fruit cart | prop | built | fruit, cart, market, street | regI fruitcart 32x22 prop |
| Handcuffs | prop | built | cuffs, arrest, police | drawn behind the back while the pose has cuffs>.5; cuff/cuffed/cuffwalk moves |
| Ladder | prop | built | climb, wood | 12x96 ladder for climb |
| Parcel | prop | built | box, carry, throw, pickup | 12x10 cardboard parcel for pick up and throw |
| Salt and pepper shakers | prop | built | salt, pepper, table | regI saltshakers 8x7 floor/table prop |
| School sign | prop | built | school, sign | regI schoolsign 28x24 prop, pixel-font SCHOOL |
| Soup bowls | prop | built | bowl, soup | regI bowls 14x5 prop (two bowls) |
| Soup pot | prop | built | soup, pot, kitchen | regI soupot 15x11 prop |
| Street lamp | prop | built | lamp, street, night, light | cast-iron post, flickers on at night, light cone and pool |
| Wheeled stretcher | prop | built | stretcher, gurney, rescue, medic | rolls on a keyed path, carries a lying character, loaded at the ambulance door |

## Props

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| armchair | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| atm | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried; interactive (see PROPACT). |
| bathtub | props/bathroom | built | prop, floor, static, american | Placed on the floor, never carried; interactive (see PROPACT). |
| bed | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| bench | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| bike | props/vehicles | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| bookshelf | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| booth | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| car | props/vehicles | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| cart | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| chair | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| coffeetable | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| cooler | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| copier | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| counter | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| desk | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| dresser | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| floorlamp | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| fridge | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| hoop | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| hydrant | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| jukebox | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| lockers | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| mailbox | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| piano | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| plant | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| pump | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| register | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| schooldesk | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| sink | props/bathroom | built | prop, floor, static, american | Placed on the floor, never carried; interactive (see PROPACT). |
| sofa | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| stove | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| table | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| toilet | props/bathroom | built | prop, floor, static, american | Placed on the floor, never carried; interactive (see PROPACT). |
| toolchest | props/furniture | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| trashcan | props/street-items | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| tv | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| vending | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| washer | props/appliances | built | prop, floor, static, american | Placed on the floor, never carried. Spawn from the Furniture row or LOCLAY. |
| wheelchair | props/hospital | built | prop, floor, static, american | Placed on the floor, never carried; interactive (see PROPACT). |

## Shield

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Brick's Shield | shield | built | defense, tank | Round blue shield with gold boss and bar. Absorbs big hits, shown with impact flash. |

## Sound

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Watch click and tick | sound | built | one turn, watch, click, tick | w_click (real lid click, music drops out under it), w_tick (real clock tick); events wclick, wtick, adapted |

## Systems

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| World props and interactions guide | systems/props | built | props, interaction, scale | Scale rule, how to add props/places/interactions, list of interactions. See references/world-props.md. |

## Tool

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Episode mixer + cue review | tool | built | audio, mix, cue sheet, master | tools/episode_mix.py (cue JSON -> master -14 LUFS, sheet, stems), tools/cue_review.py (labelled review video) |

## Vehicle

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Ambulance | vehicle | built | ambulance, rescue, siren, lights, stretcher | white van, red stripe and cross, side door opens, red/white lights, drives off |
| Fire truck | vehicle | built | fire, truck, siren, lights, rescue | red engine, ladder, red/blue light bar, siren cue, eases in and parks |
| Police car | vehicle | built | police, car, siren, lights, arrest | black-and-white sedan, red/blue bar, rear door, drives in and off |
| TV news van | vehicle | built | news, tv, van, dish, reporter | blue-and-white van, TV panel, rising satellite dish |

## Villain

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| Sovereign Krell | villain | built | krell, one turn, sovereign, brass, crown | SPECS.krl: tall (s1.18) armoured ruler; brass 3-point crown-helm with teal visor band, grey beard, black coat, brass chest plate and pauldrons; plays the vil slot via VILSPEC:'krl' |

## Weapon

| Name | Type | Status | Tags | Characteristics |
|---|---|---|---|---|
| (slot) Add weapons here | weapon/ranged | planned |  | Bows, hammers, staffs, etc. as the story needs. |
| Dominion Gauntlet | weapon | built | krell, gauntlet, core, blast | brass bracer over the near forearm and fist with a glowing core; window.KCORE sets the core colour (fire ff5a2a default), window.KSWAP 0..1 whitens it; powers/aura/blast of a gauntlet wearer take the core colour |
| Inspector's Sword | weapon/melee | built | hero, steel, one-hand | Slim silver blade, gold crossguard. Elegant, precise. Pairs with Inspector Fine. |
| Tock Blade | weapon/melee | built | villain, dark, two-hand | Long dark-violet blade with glowing red core line. Intimidating, heavy swings. |
