# The measured half of the gate (RULEBOOK.md, D) for a finished Short:  python3 engine/check.py 07_quiet/quiet.mp4   Ends with "ok", or says which rule is broken. The words are for reading against lines.json.
import re, subprocess, sys, os, numpy as np
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__))
HEAR = """import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
a = np.frombuffer(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',sys.argv[1],'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True,check=True).stdout,np.float32)
for s in WhisperModel('small.en', device='cpu', compute_type='int8', local_files_only=True).transcribe(a, beam_size=5)[0]: print(round(float(s.start),1), round(float(s.end),1), s.text)"""
def run(*c): r = subprocess.run(c, capture_output=True); return r.returncode, r.stdout, r.stderr.decode(errors='replace')
def picture(f):   # -> seconds, most big changes within one second, longest stretch in which nothing moves
    x = np.frombuffer(run('ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-vf', 'fps=30,scale=54:96:flags=area,format=gray', '-f', 'rawvideo', '-')[1], np.uint8).reshape(-1, 96, 54) / 255.
    d = np.abs(np.diff(x, axis=0)); big = [i / 30 for i in np.flatnonzero((d > .1).mean((1, 2)) > .25)]; still = max(map(len, ''.join('s' if v < .008 else ' ' for v in d.max((1, 2))).split()), default=0) / 30
    return len(x) / 30, max((sum(a <= c < a + 1 for c in big) for a in big), default=0), still
def sound(f): e = run('ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true:framelog=quiet', '-f', 'null', '-')[2]; return float(re.findall(r'I:\s+(-?[\d.]+)', e)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', e)[-1])
if __name__ == '__main__':
    f = os.path.abspath(sys.argv[1]); ep = os.path.basename(os.path.dirname(f))
    with ThreadPoolExecutor(4) as p: a, b, c, w = p.submit(picture, f), p.submit(sound, f), p.submit(run, sys.executable, f'{D}/../cast/lock.py', ep), p.submit(run, '/opt/cbx/bin/python', '-c', HEAR, f)
    (n, big, still), (lufs, peak), (lock, said, why), heard = a.result(), b.result(), c.result(), w.result()
    print(f'{n:.2f} s, at most {big} big changes in a second, longest still {still:.2f} s, {lufs} LUFS, peak {peak} dB'); print((said.decode() + why).strip()); print(heard[1].decode() or 'words not checked: ' + heard[2][-200:])
    bad = [t for t, no in (('length not 25 to 35 s', not 25 <= n <= 35), ('flashing: over 3 big changes in a second', big > 3), ('still for over 1.5 s', still > 1.5), ('loudness not -14 LUFS', abs(lufs + 14) > .7), ('peak over -1.5 dB', peak > -1.5), ('Wren: lock fails', lock), ('words not checked', heard[0])) if no]
    print('BROKEN: ' + '; '.join(bad) if bad else 'ok'); sys.exit(bool(bad))
