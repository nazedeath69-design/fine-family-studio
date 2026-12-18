# Staging Craft: characters entering, leaving and sharing a scene (researched)

## Research findings and how the studio applies them
1. **Plan doors and paths first; every move has a reason** (Videomaker, blocking; No Film School, blocking guide). -> Every entrance and exit in the shot list names its reason (arrives to deliver news, leaves to follow someone). No wandering.
2. **Entrances carry meaning.** Heroes usually enter screen left to right, villains right to left; a big entrance (door bursts open) shows power; a reveal can start in shadow (PremiumBeat, character introductions). -> Heroes and family walk in from the left, villains and antagonists from the right; the villain gets a deliberate entrance beat (slow, backlit, or door).
3. **Staging in animation: one idea at a time, silhouettes readable, group secondary characters, separate depth with overlap, size and light** (Pixune; Animation Mentor, staging). -> Main cast in the front row, NPCs in the back row (3 px apart), never more than one focal action at once; background characters hold still (breathing only) while the focus character acts.
4. **Group staging: angle people toward camera, semicircle not a line, keep faces unblocked, main characters in front with gaps** (Videomaker, blocking). -> Formations are semicircles; minimum 18 px between characters; main characters stand in the gaps between NPCs.
5. **Levels and distance show status and relationships** (No Film School). -> Heavy or powerful characters stand closer and higher in frame; a character who is withdrawing stands farther.
6. **Ease, overlap, follow-through; things do not stop all at once** (Wikipedia, follow through and overlapping action). -> Arrivals decelerate into the mark, then settle (turn to face the speaker, weight shift, coat or hat catches up). Nobody snaps into place.
7. **Continuity across a scene change: carry movement, dissolve** (Adobe, continuity editing and match cuts). -> At a scene cut the new scene starts with characters already placed (hidden by the dissolve); inside a scene nobody teleports.

## Rules the page enforces (verify with tools/stage_audit.js)
- Walk speed 24 px/s (30-32 when arriving or leaving), run 52. Start and stop ease (about 0.3 s to speed, 0.15 s to rest).
- Characters enter and leave from off-screen edges; no pop-in or pop-out inside a scene (only under a scene dissolve).
- Spacing: at least 18 px between targets; main cast y=+3, NPC rows y=-3 alternating; characters never stand within 17 px of the world edge in framed shots.
- During fights, scripted lunges are exempt from walk limits.
- Targets: pop-ins and pop-outs 0 inside scenes; big jumps only on scene cuts.

## Entrance beat template (use in every shot list)
Who enters | From (left/right/door) | Reason | Speed | Mark | What they do on arrival (turn, greet, freeze) | Who reacts

## Depth lanes (improvement pass)
Three rows on the pavement: back (-1), main (0), front (+1). Back stands 4 px further up and 8% smaller, front 4 px
lower and 8% larger; drawn back to front. `C.add(id,x,dir,mood,{lane})` places someone in a row, `C.lane(id,t,lane,dur)`
moves them (best while walking: it reads as a step aside); export `LANES:C.LANES`. Use it to stop people stacking on
one line: passers-by in the back row, someone walking close to camera in the front row, and to let a skater or
runner pass *behind* someone (the skater's carve does this itself). Held items follow the lane (heldPos).
