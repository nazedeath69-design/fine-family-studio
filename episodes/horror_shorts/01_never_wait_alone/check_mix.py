# self-check of the finished sound: loudness, every scripted line heard by Whisper. /opt/cbx/bin/python check_mix.py file
import sys, re, json, subprocess, numpy as np
from faster_whisper import WhisperModel
f = sys.argv[1]; print(*re.findall(r'(?:I|LRA|Peak): +[-0-9.]+', subprocess.run(['ffmpeg', '-nostdin', '-hide_banner', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr[-900:]))
a = np.frombuffer(subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True).stdout, np.float32)
M = WhisperModel('small.en', device='cpu', compute_type='int8', local_files_only=True); h = ' '.join(s.text for s in M.transcribe(a)[0]); print(h); print('last 3 s:', ' '.join(s.text for s in M.transcribe(a[-48000:])[0]))
