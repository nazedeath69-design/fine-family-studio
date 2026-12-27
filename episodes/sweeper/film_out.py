# Frames -> mp4 in four parts at once, then the sound. calm + 4x upscale come from film.encode of the long films.
import subprocess, sys, os, film
FPS, N = 30, 4
def part(length, frame, k, fn): n = round(length * FPS); film.encode((frame(i / FPS) for i in range(n * k // N, n * (k + 1) // N)), fn)
def render(script, name, length, frame, out, sound):
    tmp = os.environ.get('SW_TMP', '/tmp/sweeper'); os.makedirs(tmp, exist_ok=True); f = [f'{tmp}/{name}{k}.mp4' for k in range(N)]; ps = [subprocess.Popen([sys.executable, script, 'part', str(k), f[k]]) for k in range(N)]; assert not any([p.wait() for p in ps])
    open(f'{tmp}/{name}.txt', 'w').write(''.join(f"file '{x}'\n" for x in f)); sound(f'{tmp}/{name}.wav')
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{tmp}/{name}.txt', '-i', f'{tmp}/{name}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
