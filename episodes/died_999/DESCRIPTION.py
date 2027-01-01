"""python3 DESCRIPTION.py > DESCRIPTION.txt: the text for YouTube, its chapters counted from the finished sections"""
import importlib, sys, os, contextlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): P = {n: importlib.import_module(f'part{n}') for n in '1 2 3 3b 4 5 6 7 8'.split()}
LEN = {n: getattr(m, f'LEN{"9" if n == "1" else n}') if n in '123' else getattr(m, f'R{n.upper()}').LEN for n, m in P.items()}
CH = [('1', None, 'The first time I died'), ('2', None, 'Everything except fighting'), ('3', None, 'Learning the twelve moves'), ('3b', None, 'Five foes, each stronger'), ('4', None, 'The Black Knight'), ('5', None, 'Why he kills me'), ('6', None, 'The last morning'), ('7', None, 'The Evenfall'), ('8', None, 'The next day')]
t, out = 0., []
for n, _, name in CH: out.append(f'{int(t // 60)}:{int(t % 60):02d} {name}'); t += LEN[n]
print('''I died on the same day 999 times. Same bell, same boots in my face, same Black Knight. And every time, he only ever killed me.

Tobin is number 64 of 64: the weakest squire in the kingdom, in a helmet that is too big. He never gets stronger. Only what he learns comes back with him. So he learns, one death at a time, until he finds out what the Black Knight has been trying to tell him.

A complete 2D anime fantasy film in one video: a time loop, a fight learned move by move, and one morning that will not come back.

Contains animated blood and fighting.

What would you do on day one? Tell me in the comments.

CHAPTERS
''' + '\n'.join(out) + '''

#anime #animation #fantasy

MUSIC
"Uncharted Lands" by Finn Anderson (CC BY 4.0, freemusicarchive.org)
"Dream Raid Part I", "The Fall of Arcana", "Blackmoor Ninjas" and "Leap Into Eternity (Live Orchestra)" by Matthew Pablo (CC BY 3.0, opengameart.org)
"Darkness March" by Alexandr Zhelanov (CC BY 4.0, opengameart.org)
"Calm Piano Melody - Last hope" by Robbnix (CC BY 4.0, freesound.org/s/721570)
"Distant Sad Piano" by PatrickLieberkind (CC BY 4.0, freesound.org/s/216669)
Also, with thanks: RandomMind, Migfus20, guitarman213, secondbody and msx2plus (CC0)

SOUNDS
CC BY 4.0, freesound.org: Metzik (371222), hykenfreak (207755), MeijstroAudio (377303), univ_lyon3 (540978), kev_durr (426205)
CC BY 3.0, freesound.org: limbo63 (263602, 263604, 263607, 263608), GET_Accel (427257), InspectorJ (352182, 419231), jorickhoofd (178658), n_audioman (321956), pbrproductions (418831), J.Zazvurek (60774)
"Free Cinematic Sound Effects" by Gregor Quendel (CC BY 4.0, opengameart.org)
"2 High Quality Explosions" by Michel Baradari (CC BY 3.0, opengameart.org)
Music and sounds were cut, mixed and in places changed in speed.
Licences: https://creativecommons.org/licenses/by/3.0/ and https://creativecommons.org/licenses/by/4.0/

VOICES
Made by computer with Chatterbox. Built with the VCTK Corpus, CSTR, University of Edinburgh (CC BY 4.0).
Story, pictures and sound: PixelLifeBits''')
