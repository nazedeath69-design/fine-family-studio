# Channel 2 (the Muddles) voices: the studio's offline voice tool (skills/fine-family-studio/tools/vo.py)
# with the Muddles' own Voice Bible. No voice blend is shared with the Fine Family cast.
#   ~/.local/share/uv/tools/kokoro-tts/bin/python vo2.py lines.json out.json   [{who,text,emo}] -> [{file,dur}]
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'skills', 'fine-family-studio', 'tools'))
import vo
vo.BIBLE.update({
    'dana': dict(name='Mom (Dana)', voice='af_sarah:60,af_kore:40', sp=0.96, st=-1, fx=''),   # dry, deadpan
    'rob':  dict(name='Dad (Rob)',  voice='am_liam',                sp=0.95, st=-2, fx=''),   # soft, conflict-avoider
    'zoe':  dict(name='Zoe',        voice='af_bella:50,af_nova:50', sp=1.04, st=1,  fx=''),   # sharp teen
    'milo': dict(name='Milo',       voice='af_aoede:50,af_river:50', sp=1.06, st=4, fx=''),   # synthetic kid: adult blend raised 4 st
})
shared = {b['voice'] for k, b in vo.BIBLE.items() if k not in ('dana', 'rob', 'zoe', 'milo')}
assert not shared & {vo.BIBLE[k]['voice'] for k in ('dana', 'rob', 'zoe', 'milo')}, 'channel 2 must not reuse a Fine Family voice'
out = []
for q in json.load(open(sys.argv[1])):
    fn, d = vo.cached(q['who'], q.get('emo', 'neutral'), q['text'], q.get('take', 0)); out.append({'file': fn, 'dur': round(d, 3)})
    print(f"{q['who']:5s} {d:5.2f}s  {q['text']}", flush=True)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
