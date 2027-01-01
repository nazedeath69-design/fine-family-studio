# ../sealed_1000/speak.py for this folder: same commands, but lines.json, voices/ and voice/ of died_999. SEC=2 python3 speak9.py ... = lines2.json and voice2/
import os, re; p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../sealed_1000/speak.py'); s_ = os.environ.get('SEC', '')
exec(compile(re.sub(r"(\{D\}/voice)(?=[/'])", r'\g<1>' + s_, open(p).read().replace('lines.json', f'lines{s_}.json')).replace('num_threads(4)', 'num_threads(3)'), p, 'exec'))   # __file__ is this file, so its D is this folder
