"""Esempio (reel mercoledì 02/12/2026): monta la traccia voce da pezzi ElevenLabs usando i tempi delle parole
(trascrizione eleven_scribe_v1), accorcia le pause, accelera dell 8% e scrive voce6.mp3, words6.json (sottotitoli) e durs6.json
(durata di ogni scena, nello stesso ordine della storia). Da adattare: sorgenti, intervalli in order[] e parole."""
import wave, numpy as np, json, subprocess
TEMPO=1.08; GAPMAX=0.15; SEG_GAP=0.1
def rd(p):
    w=wave.open(p); return np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32), w.getframerate()
A={'o':rd('o.wav')[0],'h':rd('hook.wav')[0],'p8':rd('p8.wav')[0]}; sr=44100
Wo=json.load(open('words-o.json'))['words']; Wo=[w for w in Wo if w['type']=='word']
Wh=[{"text":"Dieci","start":0,"end":0.32},{"text":"decimi","start":0.4,"end":0.72},{"text":"naturali...","start":0.8,"end":1.68},{"text":"eppure","start":1.76,"end":2.16},{"text":"è","start":2.32,"end":2.36},{"text":"ipermetrope.","start":2.4,"end":3.28},{"text":"Ecco","start":3.52,"end":3.76},{"text":"i","start":3.8,"end":3.84},{"text":"cinque","start":3.92,"end":4.16},{"text":"test","start":4.24,"end":4.48},{"text":"per","start":4.56,"end":4.64},{"text":"scoprirlo.","start":4.72,"end":5.52}]
W8=json.load(open('w8.json'))
WS={'o':Wo,'h':Wh,'p8':W8}
def rms(x): x=x[np.abs(x)>300]; return float(np.sqrt(np.mean(x**2)))
ref=rms(A['o'][int(8*sr):int(40*sr)]); A['h']*=ref/rms(A['h']); A['p8']*=ref/rms(A['p8'])
def seg(src, t0, t1):
    ws=[w for w in WS[src] if w['start']>=t0-0.01 and w['end']<=t1+0.01]
    a=A[src]; out=[]; words=[]; cur=0.0
    s0=max(0,ws[0]['start']-0.04)
    for i,w in enumerate(ws):
        st=w['start']; en=w['end']+(0.08 if i==len(ws)-1 else 0)
        if i: 
            gap=st-ws[i-1]['end']; keep=min(gap,GAPMAX if gap<0.5 else 0.26)
            # piece from prev end to prev end+keep (silence/breath region)
            pe=ws[i-1]['end']; out.append(a[int(pe*sr):int((pe+keep)*sr)]); cur+=keep
        else:
            out.append(a[int(s0*sr):int(st*sr)]); cur+=st-s0
        words.append({'text':w['text'],'start':cur,'end':cur+(w['end']-st)})
        out.append(a[int(st*sr):int(en*sr)]); cur+=en-st
    x=np.concatenate(out)
    return x, words
order=[('h',0,5.6),('o',20.0,26.9),('o',27.2,34.0),('o',34.3,42.4),('o',42.7,51.0),('p8',0,10.4),('o',57.6,64.8),('o',65.0,70.7),('o',70.9,77.3),('o',77.7,82.6)]
pieces=[];allw=[];starts=[];t=0.0
for src,a,b in order:
    x,ws=seg(src,a,b); starts.append(t)
    for w in ws: allw.append({'text':w['text'],'start':(w['start']+t)/TEMPO,'end':(w['end']+t)/TEMPO})
    pieces+= [x, np.zeros(int(SEG_GAP*sr),np.float32)]; t+=len(x)/sr+SEG_GAP
y=np.concatenate(pieces)
with wave.open('n6.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(np.clip(y,-32768,32767).astype(np.int16).tobytes())
subprocess.run(['ffmpeg','-loglevel','error','-y','-i','n6.wav','-af',f'atempo={TEMPO}','-c:a','libmp3lame','-b:a','192k','voce6.mp3'],check=True)
starts=[s/TEMPO for s in starts]; tot=t/TEMPO
durs=[round(starts[i+1]-starts[i],3) for i in range(len(starts)-1)]+[round(tot-starts[-1]+1.3,3)]
json.dump(allw,open('words6.json','w'),ensure_ascii=False)
json.dump(durs,open('durs6.json','w'))
print(durs, round(sum(durs),2))
hw=[w for w in allw if w['start']<5]; print([(w['text'],round(w['start'],2)) for w in hw])
