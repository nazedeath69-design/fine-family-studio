#!/bin/bash
# Voice Studio (github.com/msrbuilds/voice-studio, MIT): free voices with directed emotions, on our own computer, no credits. Engine: Qwen3-TTS CustomVoice (Apache-2.0).
#   voice_studio.sh setup <folder>                     once per computer, 9 GB
#   voice_studio.sh start <folder>                     then http://localhost:8880, or:
#   voice_studio.sh say <voice> "<feeling>" "<text>" out.wav [seed]
#   voices: Vivian Serena Ono_Anna Sohee (women), Ryan Aiden (men, English), Dylan Eric Uncle_Fu (men, Chinese speakers)
set -e; U=http://localhost:8880/api; get() { curl -s --noproxy '*' "$@"; }
case $1 in
setup) [ -d "$2" ] || git clone -q https://github.com/msrbuilds/voice-studio "$2"; cd "$2"   # tried with commit 4ffa945
  grep -v kittentts backend/requirements.txt > backend/req_no_kitten.txt   # the Kitten package is broken (wrong version inside), we do not use it
  for v in "venv req_no_kitten.txt" "venv-qwen requirements-qwen.txt"; do set -- $v; uv venv -q --allow-existing --python 3.11 backend/$1; uv pip install -q --python backend/$1/bin/python torch torchaudio --index-url https://download.pytorch.org/whl/cpu; uv pip install -q --python backend/$1/bin/python -r backend/$2; done
  echo ok > backend/venv-qwen/.qwen-ready; echo -n qwen > backend/.last_engine; cd frontend; npm install --no-audit --no-fund --silent; npm run build ;;
start) cd "$2"; setsid nohup backend/venv/bin/python -m backend.cli --device cpu --host 127.0.0.1 --port 8880 > server.log 2>&1 &
  until get -f $U/health >/dev/null; do sleep 2; done; get -X POST $U/engines/qwen/download >/dev/null; until s=$(get $U/engines/qwen/download); [[ $s == *'"state":"done"'* || $s == *'"state":"error"'* ]]; do sleep 5; done; get -X POST $U/engines/qwen/load | cut -c1-60 ;;
say) python3 -c 'import json,sys; v,f,t,s=sys.argv[1:]; print(json.dumps(dict(text=t,engine="qwen",seed=int(s),force_regenerate=True,speakers=[dict(name="Speaker 1",voice=v,instruct=f)])))' "$2" "$3" "$4" "${6:-1}" | get --fail-with-body -X POST $U/synthesize -H 'content-type: application/json' -d @- -o "$5" ;;
*) sed -n 2,6p "$0" ;;
esac
