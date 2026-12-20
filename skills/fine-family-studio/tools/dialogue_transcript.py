# Word-level transcript of the episode's dialogue from our own voice files (no transcription service):
# speech spans per line via ffmpeg silencedetect, words spread over the spans by length.
import json,re,subprocess,sys,os
ep=sys.argv[1];out=sys.argv[2]
C=json.load(open(os.path.join(ep,'part1_audio_cues_cut.json')))['cues']
words=[];lines=[]
for c in C:
  if c['layer']!='DLG':continue
  f=os.path.join(ep,c['snd']);txt=c['desc'].split(':',1)[-1].strip()
  r=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f,'-af','silencedetect=n=-38dB:d=0.12','-f','null','-'],capture_output=True,text=True).stderr
  dur=float(re.search(r'Duration: (\d+):(\d+):([\d.]+)',r).groups()[2])+60*float(re.search(r'Duration: (\d+):(\d+)',r).group(2))
  ss=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)];se=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
  sil=list(zip(ss,se+[dur]*(len(ss)-len(se))))
  spans=[];p=0
  for a,b in sil:
    if a>p+.02:spans.append((p,a))
    p=b
  if p<dur-.02:spans.append((p,dur))
  if not spans:continue
  W=txt.split();tot=sum(b-a for a,b in spans);ch=sum(len(w) for w in W) or 1
  # assign words to spans in order, proportional to span length
  i=0;acc=0
  for a,b in spans:
    share=(b-a)/tot*ch;k=[];n=0
    while i<len(W) and (n<share*0.999 or not k) and (len(W)-i)>0:
      k.append(W[i]);n+=len(W[i]);i+=1
      if n>=share:break
    if not k:continue
    t=a;step=(b-a)/sum(len(w) for w in k)
    for w in k:words.append({'text':w,'start':round(c['t']+t,3),'end':round(c['t']+t+len(w)*step,3),'shot':c['shot'],'line':c['snd']});t+=len(w)*step
  for w in W[i:]:words[-1]['text']+=' '+w
  lines.append({'shot':c['shot'],'t':c['t'],'end':round(c['t']+spans[-1][1],3),'snd':c['snd'],'text':txt,'inner_pauses':[(round(a,2),round(b-a,2)) for a,b in sil if a>spans[0][0] and b<spans[-1][1]]})
words.sort(key=lambda w:w['start'])
json.dump({'words':words},open(out,'w'));json.dump(lines,open(out.replace('.json','_lines.json'),'w'),indent=0)
print(len(lines),'lines',len(words),'words')
