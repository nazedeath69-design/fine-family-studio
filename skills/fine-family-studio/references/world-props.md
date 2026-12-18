# World props, places and interactions

## Scale rule (do not break)
- A character is about 52 px tall (Inspector with hat). Real world: 0.3 px per cm.
- Furniture and fixtures are drawn at true scale (fridge 54, stove 27, sofa 60x26, bed 62x24, bookshelf 54, vending machine 54, taxi 112x42). The basketball hoop is 72 (real would be 90, shortened on purpose).
- Carried items are about 2x real size so the hands read. Scale per item lives in `ISC` (0.5, 0.75 or 1, so pixels stay clean). Doors are 66 px (taller than real on purpose, chibi).
- Check a new prop with tools/prop_audit.js and the lineup against a 52 px marker before adding it.

## Adding things
- New item or prop: `regI(name,w,h,drawFn,isProp)` in the props block. Props pass `1` last and never get carried. Small items also go into `ISC`.
- New place: `LOCB.<id>=function(R,SW,SH,GY,night){...}` (wall, floor, window, signs; letters only, the font has no digits), a `LOCLAY.<id>` list of `[prop,x,depth]`, and an entry in `LOCNAMES`.
- New interaction: add the kind to `PROPACT` (types: sit, watch, cook, press, dance, take, shoot, toss, ride, drive, push, pat, toggle). `take` hands over the item named in `give`. Visual state (open fridge, TV flicker, lamp glow) goes in `propFx`.
- Depth: props sit at y -5 to 9. A character is drawn in front of anything with a smaller y. A chair a character sits on should have y smaller than the character.

## Interactions built (page buttons: Place row, Furniture row, Use nearest, click a thing)
sit: chair, sofa, armchair, bench, booth, school desk, bed (sleepy), desk (typing), piano (plays).
watch: TV with flicker. cook: stove with flame and steam. press: washer, copier, gas pump.
dance: jukebox. take (opens, hands over an item that is then used): fridge, vending machine, water cooler, mailbox, lockers, bookshelf, tool chest, register.
shoot: basketball into the hoop (arc passes the rim at about 56 px). toss: paper into the trash can. ride: bike. drive: taxi leaves, returns. push: shopping cart.
pat: hydrant, plant, dresser, tables, counter. toggle: floor lamp glow.

## Checks run (Cycle 14)
All 35 props: the task finishes, nobody stays hidden, the car returns to its spot, the ball crosses the rim. Buttons, Use nearest and canvas click all start the right interaction. Smoke run 0 errors.

## Cycle 15 additions
Places: bathroom, library, hospital, airport, bank (17 places in total with the street, briefing room, harbor and the 12 earlier ones). Props: toilet, sink (running water), bathtub, ATM (screen flicker, hands over a receipt), wheelchair (push). Item: suitcase. A `LOCLAY` entry with a fourth value of 1 spawns a loose, carryable item instead of fixed furniture.

## Depth and realism (Cycle 16)
- Cast shadows are the real silhouette of the sprite, sheared to the floor (light from the upper left), for props, items and characters (`castShadow`, `itemDepth`, `charDepth`). Props near a wall also throw a soft shadow on the wall.
- Glossy floors (`GLOSS`: kitchen, diner, supermarket, hospital, airport, bank, subway, bathroom, classroom, office) mirror characters and props faintly.
- Rooms (`INT`) get a depth pass in `depthPass`: dark ceiling and corners, floor falloff, perspective floor lines, a window light patch.
- Wheels turn with the distance travelled (`WHEELS`, `wheelsFx`): taxi (bar spokes and tread), bike (spokes and pedals), cart, wheelchair. The taxi bounces and kicks dust while driving. To give a new wheeled prop spinning wheels, add an entry to `WHEELS` with wheel centres in sprite pixels.

## Prop contrast rule (improvement pass)
A prop must read against what is directly behind it. Check with `tools/contrast_audit.py frame.jpg name:x,y,w,h ...`
(world px): it passes with brightness contrast >= 1.6 OR colour difference (CIE76 dE) >= 25 against a 3 px ring
round the prop. A failing prop gets a 1 px dark outline (pixel-art selout) or a different colour. Examples: the cafe
cup (white on pale glass, 1.09) got a dark outline (7.0); the pink hopscotch chalk passes on hue (dE 31) though its
brightness matches the pavement.
