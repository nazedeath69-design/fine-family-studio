#!/usr/bin/env python3
"""Builds part1_audio_cues.json: the Audio Cue Sheet for "One Turn", Part 1, on the Shot List's clock (18:23).
Phase 3 pass A = music, ambience, foley/SFX, [MEME] and [ANIME] cues. The dialogue bus (the 80 performed lines)
is pass B: it is added on top with the dialogue ducking rule (beds -9 dB, -15 dB in fights, 80 ms ramps).
Run: python3 part1_audio_cues.py  ->  part1_audio_cues.json"""
import json, re, os

C = []
def mm(s):  # "6:31.5" -> seconds
    m, x = s.split(':'); return int(m) * 60 + float(x)
def q(shot, t, layer, snd, desc, why, d=None, g=0, **k):
    c = dict(shot=shot, t=round(mm(t) if isinstance(t, str) else t, 2), layer=layer, snd=snd, desc=desc, why=why, g=g)
    if d: c['d'] = d
    c.update(k); C.append(c)
M = lambda n: f'music/{n}.mp3'
P = lambda n: f'sfx/p1/{n}.mp3'
X = lambda n: f'sfx/{n}'

# ---------- Scene 1: cold open, storm (0:00-0:22) ----------
q('1.1', '0:00', 'AMB', M('amb_storm'), 'Heavy rain and thunder on the square', 'The ending glimpse: night, storm, alone', d=21.5, g=-10, loop=1, fo=1.5)
q('1.1', '0:00', 'MUS', M('threat_drone'), 'Low threat drone', 'Something huge is behind him', d=21, g=-16, fi=3, fo=2)
q('1.1', '0:02.5', 'SFX', P('fountain_splash'), 'Knee into the puddle', 'He is down', g=-10, rate=.8)
q('1.1', '0:05', 'SFX', P('cloth'), 'Wet coat as he rises, one foot at a time', 'Effort is audible', d=4, g=-12)
q('1.1', '0:06', 'SFX', P('krell_hum'), 'Krell\'s visor whine far behind', 'The threat is present before he is seen', d=6, g=-18, fi=1, fo=2)
q('1.1', 6.5, 'SFX', P('thunder_short'), 'One thunder roll before the line', 'Punctuates the vow', g=-6)
q('1.2', '0:13.4', 'SFX', X('w_click.wav'), 'CLICK of the watch crown', 'The hook\'s question lives in this sound', g=-2, cc='[watch clicks]')
q('1.2', '0:13.6', 'SFX', X('k_bell.wav'), 'Soft gold chime as the ring washes the glass', 'The power, felt not explained', g=-14)
q('1.2', '0:14.2', 'SFX', P('clock_tick'), 'The second hand ticking (backwards)', 'Carries over the cut into Scene 2', d=10.5, g=-8, mix='continues unbroken across 0:22 (Transition Spec)')

# ---------- Scene 2: bridge to morning (0:22-0:32) ----------
q('2.1', '0:21.6', 'AMB', M('amb_birds_after_rain'), 'Morning birds, wet streets drying', 'Hook-to-story bridge: same tick, new world', d=11, g=-8, fi=1.5, fo=1)
q('2.1', '0:22', 'MUS', M('family_theme'), 'Family theme enters on the tick', 'The family\'s theme, first statement', d=98, g=-12, fi=3, fo=4, mix='pivots in under the tick, no stop')
q('2.1', '0:24', 'SFX', P('pigeons'), 'Pigeons lift off the tower', 'Life in the square; tilt-down motivation', g=-12)

# ---------- Scene 3: kitchen (0:32-2:00) ----------
q('3.1', '0:31.6', 'AMB', M('amb_kitchen'), 'Breakfast kitchen room tone', 'Everyday family', d=88, g=-12, loop=1, fi=.4, fo=1)
q('3.1', '0:32', 'SFX', P('sizzle'), 'Mina\'s pan sizzling', 'Mina at the stove', d=8, g=-16, loop=1, fo=1)
q('3.1', '0:40', 'SFX', P('newspaper'), 'Gramps turns the newspaper', 'Gramps present, half-listening', g=-14)
q('3.1', '0:47', 'SFX', P('door_slam'), 'Pip bursts in', 'Pip\'s entrance: "Case partner, reporting!"', g=-10)
q('3.1', '0:48', 'MUS', M('pip_cute'), 'Pip\'s music-box motif', 'Pip\'s want, played light', d=20, g=-14, fi=1, fo=3)
q('3.2', '1:12', 'SFX', X('w_tick.wav'), 'The watch stutters: one tick backwards', 'Clue plant 1 must be heard as well as seen', g=-4, cc='[watch ticks backwards]')
q('3.3', 97.8, 'MEME', P('meme_scratch'), 'Record scratch on "Before... weather?"', 'Comic beat: everyone stops', g=-10, mix='source: Freesound CC0 (musicvision31); one line to remove')
q('3.3', '1:50', 'SFX', P('bread_break'), 'Pip drops toast crumbs', 'Breakfast chaos', g=-16)

# ---------- Scene 4: walk to school (2:00-3:14) ----------
q('4.1', '1:59.6', 'AMB', M('amb_street'), 'Morning street', 'New location', d=62, g=-12, loop=1, fi=.4, fo=2)
q('4.1', '2:00', 'MUS', M('street_day'), 'Light street groove', 'The walk; momentum', d=50, g=-14, fi=2, fo=4)
q('4.1', '2:00', 'SFX', P('steps_pavement'), 'Two pairs of footsteps (adult + kid)', 'Footsteps on the right surface', d=24, g=-16, fo=1)
q('4.1', '2:13', 'SFX', P('metal_clang2'), 'Brick\'s sofa clangs the lamppost', 'Runner gag 1', g=-6)
q('4.1', '2:13.3', 'MEME', P('meme_bonk'), 'Cartoon bonk', 'Comic beat: "Sorry. (to the lamppost) Sorry."', g=-10, mix='source: Freesound CC0 (box2228)')
q('4.2', '2:25', 'SFX', P('pages_flip'), 'Dot jogs in, notebook pages', 'Dot enters', g=-14)
q('4.2', '2:30', 'SFX', P('clock_tick'), 'Compass needle spinning (fast ticks)', 'The case starts with a concrete clue', d=4, g=-14, rate=1.8)
q('4.3', '2:50', 'MUS', M('family_theme'), 'Family theme, soft, solo', 'Emotional turn: "The job is to come home."', d=24, g=-14, fi=2, fo=4, off=30)
q('4.4', '3:02', 'SFX', P('school_bell'), 'School bell', 'Location + Pip has to go in', g=-12, cc='[school bell rings]')
q('4.4', '3:02', 'AMB', M('amb_playground'), 'Children in the schoolyard', 'Pip alone among the noise', d=12, g=-16, fi=1, fo=1.5)

# ---------- Scene 5: the square, the sky cracks (3:14-4:34) ----------
q('5.1', '3:13.6', 'AMB', M('amb_street'), 'Noon square, pigeons', 'New location', d=26.4, g=-12, loop=1, off=20, fo=3)
q('5.1', '3:14', 'MUS', M('pip_cute'), 'Light comic motif for the Clerk', 'Comedy before awe', d=22, g=-16, fi=1, fo=3, off=25)
q('5.1', '3:24', 'SFX', P('pigeons'), 'The Clerk\'s backwards-pigeon flap', 'The gag\'s sound', g=-10)
q('5.2', '3:40', 'SFX', P('clock_tick'), 'Tower clock ticks to 12:00... and no chime', 'Silence before the big moment', d=3, g=-8, fo=.3, mix='everything else drops out for 1.0 s after the last tick')
q('5.2', '3:44', 'ANIME', P('anime_menace'), '"Menacing" rumble sting as the sky splits', 'Homage: the JoJo-style "menacing" aura cue (original recording, no copied audio)', d=10, g=-4, fi=.2, fo=3, mix='source: Freesound CC0 (mmasonghi); one line to remove')
q('5.2', '3:44', 'SFX', P('ice_crack'), 'The sky cracks like glass', 'Inciting event', g=-4)
q('5.2', '3:45.2', 'SFX', X('k_bell.wav'), 'Light stairs fold down, step tones', 'Otherworldly, precise', g=-16, rate=1.5)
q('5.2', '3:44', 'AMB', M('amb_wind'), 'Wind rises over the square', 'Weather changes with the threat', d=50, g=-18, fi=4, fo=3)
q('5.3', '3:54', 'MUS', M('krell_theme'), 'Krell\'s theme (dark, tense)', 'The villain\'s theme, first statement', d=40, g=-10, fi=2, fo=4)
q('5.3', '3:54', 'SFX', P('krell_hum'), 'Gauntlet and visor hum as he descends', 'His signature sound', d=14, g=-16, fi=2, fo=2)
q('5.4', '4:12', 'SFX', X('pw_hum.wav'), 'Gravity core: the Guard floats up', 'Power shown without cruelty', d=3, g=-17, fo=.5)
q('5.4', '4:16', 'SFX', P('metal_clang'), 'Guard settles on the lamppost (soft)', 'Starts the lamppost runner', g=-14)
q('5.5', '4:27', 'SFX', X('k_ping.wav'), 'Visor scan locks: ping', 'Act-out: "An anomaly."', g=-8)

# ---------- Scene 6: the gate (4:34-5:24) ----------
q('6.1', '4:34', 'AMB', P('crowd_scream'), 'Crowd screaming, running', 'Panic', d=10, g=-12, fo=4)
q('6.1', '4:34', 'MUS', M('war_braams'), 'Dark war braams over the ruins', 'Invasion: deep and menacing', d=50, g=-9, fi=1, fo=3)
q('6.1', '4:36', 'SFX', P('keeper_march'), 'Keepers\' heavy mechanical march', 'Keepers advancing', d=30, g=-12, loop=1, fo=2)
q('6.1', '4:40', 'SFX', P('gate_creak'), 'Iron gate strains under Brick', 'Brick holding the gate', g=-8)
q('6.1', '4:52', 'SFX', P('metal_clang2'), 'Keeper hits the gate bars', 'Brick takes it', g=-6)
q('6.1', '4:53.4', 'SFX', P('metal_clang'), 'Second blow on the gate', 'Brick holds', g=-7)
q('6.1', '4:54.6', 'SFX', X('hit2.wav'), 'Brick punches back through the bars', 'He answers', g=-9)
q('6.1', '4:54.61', 'SFX', P('metal_clang'), 'Brass rings under the blow', 'Keepers are metal', g=-13)
q('6.2', '5:10', 'SFX', X('k_shutter.wav'), 'Mina\'s camera shutter', 'Clue plant: she records the tell', g=-8)
q('6.2', '5:12', 'SFX', X('pw_charge.wav'), 'Gauntlet swap whine (2 s white tell)', 'The tell must be audible too', d=2, g=-12, fo=.3)

# ---------- Scene 7: badge and round one (5:24-6:14) ----------
q('7.1', '5:24', 'AMB', M('amb_wind'), 'Wind in the square', 'Continuity', d=50, g=-22, off=40, fi=.5, fo=2)
q('7.1', '5:26', 'SFX', P('coin_flip'), 'Badge flips up (brass glint)', 'Human comedy: "Unlicensed universe entry"', g=-16)
q('F1', '5:44', 'MUS', M('boss_battle'), 'Boss battle loop', 'Round one', d=20, g=-10, off=.02, fi=.3, fo=1.5)
q('F1', '5:44.6', 'SFX', X('whoosh.mp3'), 'Fine\'s dash', 'First strike', g=-8)
q('F1', '5:50', 'SFX', P('fire_whoosh'), 'Fire cone roars', 'The hero loses honestly', d=3, g=-6, fo=.6)
q('F1', '5:50.4', 'SFX', X('hit4.wav'), 'Heavy hit (hit-stop + bass on resume)', 'Every hit felt', g=-4)
q('F1', '5:52', 'SFX', X('bodyfall.mp3'), 'Fine rolls across the cobbles', 'The fall', g=-6)
q('7.3', '6:04', 'SFX', P('sizzle'), 'Smoke off the coat', 'Aftermath; quiet', d=4, g=-16, fo=2)

# ---------- Scene 8: the choice and the first CLICK (6:14-6:54) ----------
q('8.1', '6:14', 'AMB', M('amb_wind'), 'Smoke and low wind over the cobbles', 'Ambience holds through the whole scene (memory beat included, filtered in pass B)', d=40, g=-24, off=10, fi=.5, fo=1)
q('8.1', '6:14', 'MUS', M('sad_piano'), 'Sad piano, distant', 'The decision, at ground level', d=12, g=-14, fi=2, fo=1)
q('8.2', '6:26', 'MUS', M('family_theme'), 'Family theme, warm, filtered (memory)', 'The promise: "Only when there\'s no other way."', d=5.5, g=-12, fi=.4, fo=.8, off=5, mix='memory vignette: low-pass 2.5 kHz in pass B')
q('8.2', '6:26', 'SFX', P('clock_tick'), 'A slower, older tick under the memory', 'Ties the watch to Gramps', d=5, g=-18, rate=.8)
q('8.3', '6:31', 'SFX', X('w_click.wav'), 'CLICK', 'The power reveal', g=-2, cc='[watch clicks]')
q('8.3', '6:31.2', 'ANIME', P('anime_riser'), 'Power-up rising whoosh into the gold ring', 'Homage: the transformation power-up rise (original recording, no voice)', d=4, off=13.5, g=-6, fo=.5, mix='source: Freesound CC BY (original_sound); one line to remove')
q('8.3', '6:33', 'SFX', P('fire_whoosh'), 'Fire parts around him (he walks through)', 'Untouched', d=4, g=-8, fi=.2, fo=1)
q('8.4', '6:46', 'MUS', M('sad_piano'), '(near-silence under Mina\'s MCU)', 'Trust crack; let the face carry it', d=8, g=-22, off=20, fi=.5, fo=2)

# ---------- Scene 9: round two (6:54-8:44) ----------
q('F2', '6:54', 'SFX', P('cloth'), 'The scorched coat thumps down', 'Stare-down in silence', g=-6)
q('F2', '6:56', 'MUS', M('boss_battle'), 'Heroic battle score', 'Round two: he is learning', d=106, g=-12, off=.11, fi=2, fo=4)
q('F2', '6:56', 'AMB', M('amb_wind'), 'Smoke and wind', 'Continuity', d=108, g=-24, loop=1, fi=1, fo=3)
q('F2', '7:00', 'SFX', P('fire_whoosh'), 'Fire passes around him', 'Adapted', d=3, g=-8, fo=.6)
for i, t in enumerate(['7:06', '7:06.4', '7:07', '7:07.6']):
    q('F2', t, 'SFX', X('pw_shieldhit.wav' if i < 2 else ('hit2.wav' if i == 2 else 'hit4.wav')), ['Block spark', 'Block spark', 'Body blow', 'HERO HIT: the hook turns Krell\'s helm'][i], 'Flurry', g=-6 if i < 3 else -3)
q('F2', '7:14', 'SFX', X('pw_charge.wav'), 'Swap tell (white, 2 s) to frost', 'The tell', d=2, g=-12)
q('F2', '7:17', 'SFX', P('ice_crack'), 'Frost locks his legs', 'Ice crack', g=-5)
q('F2', '7:22', 'SFX', X('w_click.wav'), 'CLICK, then the ice shatters off', 'The rule shown again', g=-3)
q('F2', '7:22.3', 'SFX', P('ice_crack'), 'Ice shatter', 'Freedom', g=-6)
q('F2', '7:32', 'SFX', X('clash1.mp3'), 'Fist vs gauntlet clash', 'Exchange 3', g=-4)
q('F2', '7:40', 'SFX', P('electric_zap'), 'Lightning drops him to one knee', 'Hero hit on Fine', g=-4)
q('F2', '7:40.2', 'SFX', P('thunder_roll'), 'Thunder tail', 'Weight', g=-10)
q('F2', '7:58', 'SFX', X('w_click.wav'), 'CLICK; he stands', 'Finisher of the round', g=-3)
q('F2', '8:20', 'SFX', P('krell_hum'), 'Visor begins to glow', 'Into Scene 10', d=10, g=-16, fi=2, fo=2)

# ---------- Scene 10: midpoint, the deadline (8:44-9:44) ----------
q('10.1', '8:44', 'AMB', M('amb_street'), 'The wind drops; distant city', 'Late afternoon, uneasy calm', d=60, g=-16, loop=1, off=45, fi=2, fo=2)
q('10.1', '8:48', 'SFX', P('scifi_scan'), 'HUD scan over Fine', 'Krell studies him', g=-14)
q('10.2', '9:04', 'MUS', M('threat_drone'), 'Threat drone swells', '"Then I will wound what you love."', d=14, g=-8, fi=3, fo=2)
q('10.3', '9:18', 'MUS', M('krell_theme'), 'Krell\'s theme (second statement)', 'Deadline set', d=26, g=-12, fi=1, fo=3, off=42)
q('10.3', 576.5, 'SFX', P('tower_bell'), 'The tower clock restarts: one bell', 'Ticking clock to midnight', g=-6, cc='[tower bell tolls]')
q('10.3', 577.5, 'SFX', P('clock_tick'), 'Clock ticking again', 'Deadline', d=6, g=-12, fo=1)
q('10.3', 580, 'SFX', P('keeper_march'), 'Keepers march into the hall', 'Occupation', d=8, g=-14, loop=1, fo=2)

# ---------- Scene 11: living room (9:44-10:54) ----------
q('11.1', '9:43.6', 'AMB', M('amb_living'), 'Evening living room', 'New location: home, but tense', d=70, g=-16, loop=1, fi=.4, fo=2)
q('11.1', '9:44', 'AMB', M('amb_rain'), 'First rain on the windows (faint)', 'Weather turning', d=70, g=-24, fi=10, fo=2, off=30)
q('11.1', '10:00', 'MUS', M('sad_piano_long'), 'Sad piano (enters only when Mina breaks)', 'The relationship conflict', d=50, g=-16, fi=6, fo=4, mix='silent under the first half of the argument')
q('11.2', '10:44', 'SFX', P('cloth'), 'Pip takes off the paper hat (paper rustle)', 'Pip as witness', d=2, g=-18)

# ---------- Scene 12: soup (10:54-12:04) ----------
q('12.1', '10:53.6', 'AMB', M('amb_kitchen'), 'Kitchen at night', 'The quiet scene', d=70, g=-14, loop=1, off=10, fi=.4, fo=1.5)
q('12.1', '10:54', 'AMB', M('amb_rain'), 'Rain on the kitchen window', 'Storm coming', d=70, g=-20, off=60, fi=2, fo=2)
q('12.1', '10:56', 'MUS', M('family_theme'), 'Family theme, warm', 'Relief', d=44, g=-16, fi=3, fo=3, off=20)
q('12.1', '11:00', 'SFX', P('spoon_bowl'), 'Soup ladled, spoons in bowls', 'The table', d=10, g=-14, fo=2)
q('12.1', '11:18', 'SFX', P('spoon_bowl'), 'Brick\'s 4th bowl', '"Sorry. It\'s very good soup."', d=3, g=-12, off=4)
q('12.2', '11:30', 'SFX', P('salt_clink'), 'Salt shakers moved as the plan', 'Object reveal', g=-14)
q('12.4', '11:54', 'MUS', M('sad_piano'), 'Piano under Gramps', '"Standing with someone."', d=10, g=-16, off=40, fi=1, fo=2)

# ---------- Scene 13: Pip climbs out (12:04-12:29) ----------
q('13.1', '12:03.6', 'AMB', M('amb_rain'), 'Rain on the bedroom window', 'Night', d=25, g=-12, off=90, fi=.4, fo=1)
q('13.1', '12:06', 'SFX', P('cloth'), 'Hat on, slingshot into a pocket', 'The silent choice', d=3, g=-16)
q('13.1', '12:20', 'SFX', P('window_open'), 'Window slides open; rain gets louder', 'He climbs out', g=-8)

# ---------- Scene 14: the trap and the fake victory (12:29-13:34) ----------
q('14.1', '12:28.6', 'AMB', M('amb_rain'), 'Steady rain on the plaza', 'Weather', d=65, g=-8, loop=1, off=120, fi=.4)
q('14.1', '12:29', 'MUS', M('krell_theme'), 'Krell\'s theme (third statement)', '"You came alone."', d=15, g=-12, fi=1, fo=2, off=84)
q('F3', '12:44', 'MUS', M('boss_battle'), 'Battle score, faster section', 'The fake victory', d=48, g=-11, off=59.86, fi=.5, fo=.06, mix='hard cut on "Look behind you." (13:32)')
q('F3', '12:47', 'SFX', P('electric_zap2'), 'Lightning passes around him', 'Adapted', g=-8)
q('F3', '12:55', 'SFX', P('ice_chip'), 'Frost: adapted', 'Adapted', g=-8)
q('F3', '13:02', 'SFX', P('sizzle'), 'Fire hisses off the puddles', 'Fire skipped off wet ground', d=3, g=-8, fo=1)
for i, t in enumerate(['13:08', '13:08.5', '13:09', '13:09.6', '13:10.3']):
    q('F3', t, 'SFX', X(['pw_shieldhit.wav', 'pw_shieldhit.wav', 'hit2.wav', 'hit3.wav', 'hit1.wav'][i]), 'Flurry up the steps', '5-strike flurry', g=-6)
q('F3', '13:20', 'SFX', X('hit4.wav'), 'HERO HIT: pinned to the pillar', 'The pin', g=-3)
q('F3', '13:20.1', 'SFX', P('stone_crumble'), 'Stone dust from the pillar', 'Weight', g=-8)

# ---------- Scene 15: the dark moment (13:34-14:34) ----------
q('15.1', '13:34', 'AMB', M('amb_rain'), 'Rain', 'Continuity', d=60, g=-8, loop=1, off=20)
q('15.1', '13:36', 'SFX', P('krell_hum'), 'Keeper lantern beam hum', 'Pip is seen', d=2, g=-16)
q('15.1', '13:38', 'SFX', P('steps_stone'), 'Pip slips on the wet roof', 'The slip', d=1.2, g=-10)
q('15.1', 816.4, 'SFX', P('heartbeat'), 'Heartbeat as Krell turns on Pip', 'Hostage: time stretches, the world goes quiet', d=8.2, g=-7, fi=.4, fo=1.5)
# Master Fix blueprint (R8): layered world sound - distant sirens over the ruins, Keeper servo whirs on their head turns (real recordings)
q('6.1', '4:40', 'AMB', P('siren_distant'), 'Distant sirens across the ruined city', 'Persistent world state: the city answering', d=32, g=-16, fi=2, fo=3)
q('14.1', '12:33', 'AMB', P('siren_distant'), 'Sirens far off under the rain', 'The city is still hurt', d=32, g=-22, fi=3, fo=3)
q('6.1', '4:41.8', 'SFX', P('servo'), 'Keeper lantern head swings round', 'Optic acting: the machine turns', g=-14)
q('6.1', '4:42.8', 'SFX', P('servo'), 'Second Keeper turns its lantern', 'Squad', g=-16, rate=.92)
q('10.1', '9:30', 'SFX', P('servo'), 'Keepers step in, servos whir', 'Pressure', g=-15)
q('15.1', 815.0, 'SFX', P('servo'), 'The Keeper\'s lantern swings to Pip', 'Pip is seen', g=-13)
q('15.1', '13:40.2', 'SFX', X('pw_hum.wav'), 'Gravity blast at Pip (slowed: slow motion)', 'The threat aimed at the child', d=3.2, g=-6, rate=.6)
q('15.1', '13:40.3', 'SFX', X('pw_whoosh.wav'), 'Fine dives in, slowed', 'Slow motion', g=-10, rate=.5)
q('15.1', '13:44.2', 'SFX', P('fountain_splash'), 'Fine smashed into the fountain', 'He takes it for Pip', g=-3, rate=.8)
q('15.1', '13:44.3', 'SFX', P('stone_crumble'), 'Fountain cracks', 'Weight', g=-6)
q('15.1', '13:45.25', 'SFX', P('body_fall'), 'Pip falls off the roof', 'The dark moment', g=-4)
q('15.2', '14:05', 'MUS', M('sad_piano'), 'Sad piano enters late, very soft', '"Sorry. I wanted to help."', d=17, g=-18, fi=4, fo=4, mix='music out for the first 11 s of 15.2 (rain only)')
q('15.3', '14:22', 'MUS', M('krell_theme'), 'Krell\'s theme, low, as he leaves', '"Midnight, Inspector."', d=12, g=-18, fi=1.5, fo=3, off=100)
q('15.3', '14:22', 'SFX', P('keeper_march'), 'Krell walks away (heavy, slow)', '"Midnight, Inspector."', d=6, g=-16, rate=.8, fo=2)

# ---------- Scene 16: "You never had to." (14:34-15:04) ----------
q('16.1', '14:34', 'AMB', M('amb_rain'), 'Rain', 'Continuity', d=30, g=-10, off=80, fo=1)
q('16.1', '14:34', 'SFX', P('steps_stone'), 'The family running in', 'They come', d=4, g=-12)
q('16.1', '14:40', 'MUS', M('family_theme'), 'Family theme returns', 'Fine lets them in', d=24, g=-14, fi=4, fo=2, off=45)
q('16.2', '14:56', 'SFX', X('w_tick.wav'), 'Watch ticks under both their hands', '"Then don\'t."', g=-12)

# ---------- Scene 17: the bell (15:04-15:54) ----------
q('F4', '15:04', 'AMB', M('amb_storm'), 'Storm at midnight', 'Climax weather', d=50, g=-10, loop=1)
q('F4', '15:04', 'MUS', M('boss_battle'), 'Battle score, full', 'Every family member gets a beat', d=48, g=-10, off=110, fi=1, fo=2)
q('F4', '15:06', 'SFX', P('thunder_roll'), 'Thunder (not under the line)', 'Storm', g=-8)
q('F4', '15:22', 'SFX', P('tower_bell'), 'Dot hauls the bell: BONG', 'The plan works', g=0, cc='[bell tolls]')
q('F4', '15:22.1', 'SFX', P('scifi_scan'), 'Krell\'s HUD fills with static', 'His sight is jammed', d=2, g=-12)
q('F4', '15:33', 'SFX', P('camera_flash'), 'Mina\'s FLASH hits the visor', 'Mina\'s beat', g=-3)
q('F4', '15:44', 'SFX', X('pw_blast.wav'), 'Fused fire+gravity blast', 'Krell cornered', g=-3)
q('F4', '15:45', 'SFX', P('fountain_splash'), 'Fine drops into the puddle', 'Into 18.1', g=-6, rate=.8)

# ---------- Scene 18: one turn (15:54-16:34) ----------
q('18.1', '15:54', 'AMB', M('amb_storm'), 'Storm (same as the cold open)', 'The promise paid off: it rhymes', d=40, g=-10, loop=1, fo=3)
q('18.1', '15:54', 'MUS', M('threat_drone'), 'Threat drone (as in 1.1)', 'Rhyme with the opening', d=14, g=-16, fo=2)
q('18.2', '16:08', 'SFX', X('w_click.wav'), 'CLICK (now ticking forward)', 'Mirror of 1.2', g=-2, cc='[watch clicks, ticking forward]')
q('18.2', '16:08.2', 'SFX', P('clock_tick'), 'Forward tick', 'The payoff', d=5, g=-8, fo=1)
q('F5', '16:10', 'MUS', M('climax_anthem'), 'Climax anthem', 'Finisher: family-earned opening', d=19.9, g=-11, fi=.5, fo=.06, mix='drops 60 ms before the hit (16:30.0)')
q('F5', '16:14', 'SFX', X('pw_laser.wav'), 'Fused beam roars and bends around him', 'Adapted', d=6, g=-8, fo=1)
q('F5', '16:24', 'SFX', X('pw_charge.wav'), 'White tell: he\'s switching', 'Pip\'s line', d=2, g=-10)
q('F5', '16:30.06', 'SFX', P('glass_smash'), 'HERO HIT: the gauntlet shatters', 'Finisher', g=0)
q('F5', '16:30.1', 'SFX', X('boom.mp3'), 'Shockwave sub boom, delayed tail', 'Weight', g=-4)
q('F5', '16:30.5', 'SFX', P('glass_tinkle'), 'Gems and shards tinkle on the cobbles', 'The cores scatter; one into the gutter', g=-10)

# ---------- Scene 19: the twist (16:34-17:14) ----------
q('19.1', '16:34', 'AMB', M('amb_rain'), 'Rain easing', 'Rain easing', d=40, g=-12, off=150, fo=10)
q('19.1', '16:36', 'SFX', P('krell_hum'), 'Cracked visor projection flickers', 'His dying world', d=10, g=-18, fi=1, fo=2, rate=.9)
q('19.2', '16:46', 'MUS', M('sad_piano_long'), 'Sad piano for Krell', '"Thirty days..."', d=28, g=-16, fi=2, fo=3, off=50)
q('19.3', '17:06', 'SFX', X('k_bell.wav'), 'Light stairs, step tones as he climbs', 'He is gone', g=-18, rate=1.5)

# ---------- Scene 20: morning after (17:14-17:49) ----------
q('20.1', '17:14', 'AMB', M('amb_birds_after_rain'), 'Birds after rain, drying puddles', 'Relief', d=35, g=-12, loop=1, fo=2)
q('20.1', '17:14', 'SFX', P('broom_sweep'), 'Townsfolk sweeping', 'The town rebuilds', d=6, g=-16, loop=1, fo=2)
q('20.1', '17:17', 'MUS', M('family_theme'), 'Family theme, full', 'Relief, home', d=30, g=-14, fi=2, fo=4)
q('20.1', 1043.0, 'MEME', P('meme_trombone'), 'Sad trombone on "It\'s been twelve hours."', 'Runner payoff: the Guard still on the lamppost', g=-12, mix='source: Freesound CC0 (kirbydx); one line to remove')
q('20.2', '17:33', 'SFX', X('k_bell.wav'), 'Magnifying glass catches the light', '"Partners."', g=-18, rate=2)
q('20.3', '17:43', 'SFX', X('w_tick.wav'), 'The second hand ticks backwards once', 'Re-plants the mystery', g=-6, mix='music ducks -12 dB 17:42-17:46', cc='[watch ticks backwards]')

# ---------- Scene 21: the sky fills (17:49-18:19) + title ----------
q('21.1', '17:49', 'AMB', M('amb_birds_after_rain'), 'Birds thin out as the hum grows', 'Continuity into the cliffhanger', d=14, g=-14, off=35, fo=10)
q('21.1', '17:49', 'SFX', P('krell_hum'), 'The scar hums', 'Cliffhanger begins', d=12, g=-14, fi=3, rate=.7)
q('21.1', '17:52', 'SFX', P('ice_crack'), 'The scar splits into two lights', 'Cell-like split', g=-12, rate=1.3)
q('21.2', '17:55', 'MUS', M('sky_choir'), 'Airy choir as the sky fills with lights', 'The strongest final image', d=24, g=-10, fi=6, fo=.06, mix='hard cut at 18:19')
q('21.2', '17:58', 'MUS', M('threat_drone'), 'Threat drone rising under the choir', '"All of them."', d=21, g=-12, fi=8, fo=.06)
q('title', '18:19', 'SFX', P('tower_bell'), 'One bell on the title card', 'Part 2: The Other Sky', g=-6)

# ---------- Dialogue bus (pass B): the 80 performed lines, synthetic voices from tools/vo.py, cached copies in voice/ ----------
WHO = dict(ins='Fine', min='Mina', pip='Pip', gra='Gramps', ygr='Young Gramps', dot='Dot', bri='Brick', krl='Krell', nar='Narrator',
           may='Mayor', che='Chef', cle='Clerk', gua='Guard')
STARTS = [8.8, 25.0, 47.4, 50.0, 54.5, 59.15, 61.88, 82.5, 85.6, 89.0, 93.4, 95.8, 133.6, 147.0, 155.8, 158.81, 162.07,
          171.0, 197.0, 203.01, 206.4, 238.5, 251.0, 257.5, 268.0, 277, 286, 295, 327, 332, 334.2, 337.6, 340.2, 366,
          386.8, 400, 465, 544.5, 552.4, 558.3, 566.1, 588, 590, 593.9, 598.4, 602.0, 657, 678.5, 686.5, 695.45, 700.96, 712.28,
          715.55, 716.27, 717.15, 754, 805.5, 809, 845, 850.5, 864, 880, 885.4, 893.6, 906, 910.5, 916, 922.6, 959,
          984.5, 1007, 1020.3, 1024.2, 1030.4, 1037.5, 1046, 1052, 1056.5, 1085, 1089.5]
# ---------- every fight hit gets a real impact, from the renders' own event lists (scenes/events/scNN.json, written by render.sh) ----------
import glob
HAND = [c['t'] for c in C if c['layer'] == 'SFX']
HP = {1: [(X('hit1.wav'), -13), (X('hit2.wav'), -13)], 2: [(X('hit2.wav'), -9), (X('bodyhit1.mp3'), -9)], 3: [(X('hit3.wav'), -6), (X('bodyhit2.mp3'), -6)]}
MET = [P('metal_clang'), P('metal_clang2')]
for i, f in enumerate(sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scenes', 'events', 'sc*.json')))):
    E = json.load(open(f)); sid = os.path.basename(f)[2:-5]; n = 0
    for e in E['log']:
        t = round(E['T0'] + e['t'], 3); k = e['k']; g = e.get('g') or 1
        if any(abs(t - h) < .12 for h in HAND): continue   # a hand-placed sound already sits on this frame
        if k == 'whoosh': q(sid, t, 'SFX', X('pw_whoosh.wav'), 'Keeper boot jets fire', 'Take-off', g=-11); n += 1; continue
        rcv = e.get('rcv') or ''
        if k == 'hit':
            s_, gg = HP.get(g, HP[1])[n % 2]; q(sid, t, 'SFX', s_, f'Hit ({e["who"]} on {rcv or "?"}, grade {g})', 'Every blow is heard', g=gg)
            if rcv.startswith('kp'): q(sid, t + .01, 'SFX', MET[n % 2], 'Brass rings under the blow', 'Keepers are metal', g=gg - 4)
        elif k == 'block': q(sid, t, 'SFX', X('hit1.wav'), 'Blocked', 'Guard takes it', g=-14, rate=1.15)
        elif k == 'clash': q(sid, t, 'SFX', X('clash1.mp3'), 'Fists meet', 'Clash', g=-7)
        elif k == 'whiff': q(sid, t - .08, 'SFX', X('whoosh.mp3'), 'Swing misses', 'Near miss', g=-16, rate=1.3)
        elif k == 'fall': q(sid, t, 'SFX', P('body_fall'), 'Body hits the ground', 'Weight', g=-8 if e.get('h') == 'slam' else -11)
        elif k == 'scrap': q(sid, t, 'SFX', X('smash.wav'), 'Keeper breaks apart', 'Scrap', g=-7)
        else: continue
        n += 1

VS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part1_voice_script.json')))
assert len(STARTS) == len(VS) == 80 and STARTS == sorted(STARTS)
for t, v in zip(STARTS, VS):
    q(str(v['scene']), t, 'DLG', f"./voice/line_{v['n']:02d}.flac", f"{WHO[v['who']]}: {v['text']}", f"line {v['n']} ({v['emo']})")
# R7: short lines that start an action (an exit, an attack), only where the action needed a reason
for sc_, t, n, who, text in [(3, 108.2, 81, 'ins', "Come on, partner. We'll be late."), (4, 177.6, 82, 'ins', 'See you after school, partner.'),
                             (9, 415.6, 83, 'krl', 'You should have stayed down.'), (13, 734.0, 84, 'pip', "Hold on, Dad. I'm coming."),
                             (14, 759.8, 85, 'ins', "Then let's finish this."), (17, 912.8, 86, 'krl', 'Keepers. Bring me the watch.'), (15, 818.9, 87, 'ins', 'Pip! No!'),
                             # R9 story beats (kept from the dead time): the family makes Fine eat; Pip left out
                             (12, 664.0, 88, 'gra', "You haven't touched your soup, son."), (12, 666.6, 89, 'ins', 'I keep hearing it ticking.'),
                             (12, 669.5, 90, 'min', 'Then listen to us instead. Eat.'), (13, 725.5, 91, 'pip', 'Everyone gets to help... but me.')]:
    q(str(sc_), t, 'DLG', f'./voice/line_{n}.flac', f'{WHO[who]}: {text}', f'line {n} (R7 motivating line)')

# ---------- Round 3 additions: Krell wrecks the street (5.3b), new fight moves (weave, parry, catch, wall smash) ----------
# Times are the renders' output seconds (scene start + output time of the contact, hit-stops included).
for i, (t, x) in enumerate([(243.2, 'post office upper floor'), (244.4, 'post office shop window'), (245.8, 'bank upper floor')]):
    q('5.3', t, 'SFX', P('electric_zap2'), f'Gauntlet bolt into the {x}', 'He shows what "save you" means', g=-8)
    q('5.3', round(t + .12, 2), 'SFX', P('glass_smash2') if i == 1 else P('stone_crumble'), f'The wall breaks: {x}', 'The city broken before the fight', g=-6)
q('5.3', 246.9, 'SFX', P('electric_zap'), 'Last bolt into the cobbles', 'At their feet', g=-8)
q('5.3', 247.02, 'SFX', X('boom.mp3'), 'Crater in the cobbles', 'Weight', g=-6)
q('5.3', 244.6, 'SFX', X('fire.wav'), 'Fires take hold in the broken shops', 'The street burning from here on', d=9, g=-14, fi=1.5, fo=3)
q('5.3', 245.0, 'AMB', P('crowd_scream'), 'Screams across the square', 'Panic, under Krell', d=8, g=-12, fi=.5, fo=3)
q('F1', 346.82, 'SFX', X('bodyhit1.mp3'), 'Krell catches the fist (grip)', 'Punch catch', g=-10)
q('F2', 445.2, 'SFX', X('whoosh.mp3'), 'Krell\'s cross misses: Fine weaves under it', 'Dodge', g=-12)
q('F2', 446.4, 'SFX', X('pw_shieldhit.wav'), 'Forearm parry of the haymaker', 'Block', g=-8)
q('F2', 447.1, 'SFX', X('hit2.wav'), 'Counter punch into the opening', 'Answer', g=-6)
q('F2', 492.4, 'SFX', X('bodyhit1.mp3'), 'Fine catches Krell\'s cross (grip)', 'Punch catch', g=-10)
q('F2', 493.3, 'SFX', X('hit4.wav'), 'Haymaker: Krell flies into the post office wall', 'Toss', g=-5)
q('F2', 494.0, 'SFX', X('smash.wav'), 'The shopfront breaks around him', 'Environment destruction', g=-6)
q('F2', 494.05, 'SFX', P('stone_crumble'), 'Masonry falls on him', 'Weight', g=-8)
q('F3', 790.9, 'SFX', X('pw_shieldhit.wav'), 'Forearm parry of Krell\'s answer', 'Block', g=-8)

head = """# Audio Cue Sheet: "One Turn", Part 1

Phase 3, pass B: music, ambience, foley/SFX, homage and meme cues, and the dialogue bus (80 performed lines), on the Shot List's clock (18:23).
Under every line music and ambience duck -9 dB (-15 dB in fights), 80 ms ramps; voices are synthetic (tools/vo.py), files in `voice/`.
Every recording is real and licensed (CC0 or CC BY, Freesound via Openverse); credits in `assets/music/CREDITS.md` and `assets/sfx/CREDITS.md`.
Fight micro-hits come from the fight renders themselves (`tools/fight_audio.py`) in the alignment phase; the key hits are placed here.
**[MEME]** and **[ANIME]** cues can each be removed with one line in `part1_audio_cues.py` (`mute=1`).
Built with `python3 part1_audio_cues.py && python3 ../../skills/fine-family-studio/tools/episode_mix.py part1_audio_cues.json part1_audio_mix.wav --sheet part1_audio_cue_sheet.md`.

"""
for c in C:  # ambience sits under music: -4 dB trim, and no bed hotter than -8 dB
    if c['layer'] == 'AMB': c['g'] = min(c['g'] - 4, -8)
    if c['layer'] == 'AMB' and ('amb_rain' in c['snd'] or 'amb_storm' in c['snd']): c['g'] -= 3   # R10: director: the rain is too loud
    if c['layer'] in ('SFX', 'MEME', 'ANIME'): c['g'] -= 5   # one-shots: keep the peak-to-loudness ratio inside 12 dB
for c in C:
    if 'HERO' in c.get('desc', ''): c['hero'] = 1   # hero hits may sit 1 dB closer to the voices
json.dump({'length': 18 * 60 + 23, 'lufs': -13.7, 'bus_ratio': 1.0, 'sfx_cap': -23, 'sfx_duck': -6, 'fights': [[344, 364], [414, 524], [764, 812], [904, 954], [970, 994]], 'dips': [[72, 80, -10], [819.2, 824.4, -26], [819.3, 824.2, -9], [1062, 1066, -12]], 'lowpass': [[386, 391.5, 2500]], 'sheet_head': head, 'cues': C}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part1_audio_cues.json'), 'w'), indent=0)
print(len(C), 'cues;', sum(c['layer'] == 'MEME' for c in C), 'meme;', sum(c['layer'] == 'ANIME' for c in C), 'anime')

# ---------- R7 continuous flow: the edit removes dead time (cuts.json from scenes/cutplan.js); the mix and the subtitles run on the cut clock ----------
CUTS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cuts.json'))) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cuts.json')) else []
def cut(t):  # render clock -> cut clock (a time inside a removed span lands on its start)
    return round(t - sum(min(max(t - c['t0'], 0), c['t1'] - c['t0']) for c in CUTS), 3)
def inside(t): return any(c['t0'] < t < c['t1'] for c in CUTS)
CC, dropped = [], []
for c in C:
    if c['layer'] == 'DLG': assert not inside(c['t']), f"line inside a cut: {c['desc']}"
    if inside(c['t']) and not c.get('d'): dropped.append(c); continue   # a one-shot in removed dead time goes with it
    n = dict(c); n['t'] = cut(c['t'])
    if c.get('d'): n['d'] = round(max(.3, cut(c['t'] + c['d']) - cut(c['t'])), 2)
    CC.append(n)
# R9 J/L split edits at location cuts (sound leads the picture in, trails it out): an ambience that hard-starts on a cut
# (fade-in <= 0.5 s) starts 0.6 s early under the outgoing shot with a 0.9 s fade-in (J-cut); the ambience it replaces carries
# 0.5 s past the cut and fades out over at least 0.9 s (L-cut). Murch/StudioBinder split-edit practice; nothing else moves.
SCN = set()   # scene starts on the cut clock, from the Shot List main table (as scenes/lib.js windows())
for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part1_shotlist.md')).read().split('\n'):
    c = [x.strip() for x in l.split('|')]
    if len(c) > 12 and re.match(r'^\d+:\d\d$', c[3]): SCN.add(cut(int(c[3].split(':')[0]) * 60 + int(c[3].split(':')[1])))
JL = 0
for n in CC:
    if n['layer'] == 'AMB' and n['t'] > 1 and n.get('fi', 0) <= .5 and min(abs(n['t'] - x) for x in SCN) < .5:
        t0 = n['t']; n['t'] = round(t0 - .6, 3); n['d'] = round(n['d'] + .6, 2); n['fi'] = .9; JL += 1
        for o in CC:
            if o is not n and o['layer'] == 'AMB' and o.get('d') and abs(o['t'] + o['d'] - t0) < .35:
                o['d'] = round(o['d'] + .5, 2); o['fo'] = max(o.get('fo', 0), .9)
print('J/L split edits:', JL)
cfg = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part1_audio_cues.json')))
R = lambda L: [[cut(a), cut(b)] + list(x) for a, b, *x in L]
cfg.update(cues=CC, length=round(cut(cfg['length']), 2), fights=R(cfg['fights']), dips=R(cfg['dips']), lowpass=R(cfg['lowpass']))
json.dump(cfg, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'part1_audio_cues_cut.json'), 'w'), indent=0)
print(f"cut clock: {len(CUTS)} cuts, {sum(c['t1'] - c['t0'] for c in CUTS):.1f} s out, length {cfg['length']} s; dropped one-shots: {[round(d['t'], 2) for d in dropped]}")
