#!/usr/bin/env python3
"""Render the 'How to read the picture' narration in Tarun voice B, one file per part.
Usage: python3 batch_b.py --ref ref.wav --parts parts.json --outdir out"""
import argparse,json,os,re,torch,torchaudio
p=argparse.ArgumentParser();p.add_argument('--ref',required=True);p.add_argument('--parts',required=True);p.add_argument('--outdir',default='out')
a=p.parse_args();os.makedirs(a.outdir,exist_ok=True)
from chatterbox.tts import ChatterboxTTS
torch.set_num_threads(2);m=ChatterboxTTS.from_pretrained(device='cpu')
for i,t in enumerate(json.load(open(a.parts))):
    o=f'{a.outdir}/part{i+1}.wav'
    if os.path.exists(o): continue
    sents=[s for s in re.split(r'(?<=[.!?:])\s+',t) if s];ch=[];cur=''
    for s in sents:
        if len(cur)+len(s)<260: cur=(cur+' '+s).strip()
        else: ch.append(cur);cur=s
    if cur: ch.append(cur)
    w=[]
    for c in ch: w+=[m.generate(c,audio_prompt_path=a.ref,exaggeration=0.5,cfg_weight=0.5),torch.zeros(1,int(m.sr*0.35))]
    torchaudio.save(o+'.tmp.wav',torch.cat(w,1),m.sr);os.replace(o+'.tmp.wav',o);print('done',o,flush=True)
