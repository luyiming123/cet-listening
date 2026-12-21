"""Build the guided lesson, standalone tracks and offline page. Python 3.11+."""
from drills import *
from concurrent.futures import ThreadPoolExecutor
import wave,base64,tempfile,shutil
from array import array
HZ=24000
def decode(path):
    raw=run('ffmpeg','-v','error','-xerror','-i',path,'-ar',str(HZ),'-ac','1','-f','s16le','-')
    samples=array('h',raw)
    frame=HZ//100
    active=[i for i in range(0,len(samples),frame) if sum(a*a for a in samples[i:i+frame])>frame*55**2]
    a,b=active[0],active[-1]+frame
    return raw[2*max(0,a-1920):2*(b+2880)],min(a,1920)/HZ,min(len(samples)-b,2880)/HZ,(b-a)/HZ

class Sequence:
    def __init__(self):
        self.parts=[]
        self.t=0
        self.start=[]
    def add(self,path,gap):
        raw,h,t,d=wav[path]
        self.start.append(round(self.t+gap-.07,3))
        self.parts.append((path,gap))
        self.t+=gap+d
    def group(self,paths,first=1.7,turn=.56):
        for i,p in enumerate(paths):self.add(p,turn if i else first)
    def save(self,folder,name,tail):
        p=folder/(name+'.wav')
        last=0
        with wave.open(str(p),'wb') as f:
            f.setparams((1,2,HZ,0,'NONE','NONE'))
            for path,gap in self.parts:
                raw,h,t,d=wav[path]
                assert gap>=last+h
                f.writeframesraw(bytes(round((gap-last-h)*HZ)*2))
                f.writeframesraw(raw)
                last=t
            f.writeframesraw(bytes(round((tail-last)*HZ)*2))
        self.t+=tail
        return p

def create(scale=1):
    ch=[Sequence() for _ in titles]
    points=[[] for _ in titles]
    def mark(i):
        points[i].append(len(ch[i].parts))
    for i in (0,5):
        b=ch[i]
        b.add(intro[i],.45)
        mark(i)
        b.group(D,23*scale if not i else 8*scale)
        for k,q in enumerate(Q[:4]):
            mark(i)
            b.add(q,1.7 if not k else 10)
        b.add(p5,10)
        mark(i)
        b.group(P,2,.45)
        mark(i)
        b.add(Q[4],1.7)
        if i:b.add(end,10)
    b=ch[1]
    b.add(intro[1],.4)
    for i,(_,_,a,z) in enumerate(focus):
        mark(1)
        b.add(cues[i],14*scale if i else 2)
        b.group(S[a:z],1.7)
    b=ch[2]
    b.add(intro[2],.4)
    for i,p in enumerate(excerpts):
        mark(2)
        b.add(p,(10+len(dictation[i-1][1].split())*.85)*scale if i else 2)
        b.add(p,4.5*scale)
    b=ch[3]
    b.add(intro[3],.4)
    for i,p in enumerate(S):
        mark(3)
        b.add(p,(wav[S[i-1]][3]*1.1+1.1)*scale if i else 2)
    b=ch[4]
    b.add(intro[4],.4)
    for i,(cue,rows) in enumerate(pairs):
        mark(4)
        b.add(cue,6*scale if i else 2)
        b.group(rows,1.5)
        b.group(rows,14*scale)
    tails=[10,14*scale,20*scale,(wav[S[-1]][3]*1.1+1.1)*scale,6*scale,1.5]
    secs=[round(c.t+t,3) for c,t in zip(ch,tails)]
    return ch,tails,secs,[[round(sum(secs[:i])+ch[i].start[j],3) for j in idx] for i,idx in enumerate(points)]

def encode(folder,files,name):
    # FFmpeg joins lossless chapter files, so encoding introduces no intermediate MP3 padding.
    listing=folder/'list.txt'
    listing.write_text(''.join("file '"+p.name+"'\n" for p in files),encoding='ascii')
    target=OUT/(name+'.mp3')
    run('ffmpeg','-v','error','-y','-f','concat','-safe','1','-i',listing,'-c:a','libmp3lame','-b:a','96k',target)
    return target

def generate():
    global wav
    register()
    OUT.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        wav=dict(zip(jobs,pool.map(decode,jobs)))
    for group,lines,gap in ((D,dialogue,.56),(P,passage,.45)):
        secs=sum(wav[p][3] for p in group)+gap*(len(group)-1)
        print('WPM:',round(sum(len(s.split()) for _,s,_ in lines)*60/secs),secs)
    base=sum(create(1)[2])
    slope=(sum(create(1.1)[2])-base)*10
    factor=min(1.25,max(.8,1+(1800-base)/slope))
    chapters,tails,secs,points=create(factor)
    print('Durations:',secs,sum(secs),'practice pause multiplier',round(factor,3),flush=True)
    starts=[round(sum(secs[:i]),3) for i in range(len(chapters))]
    with tempfile.TemporaryDirectory() as tmp:
        folder=Path(tmp)
        files=[c.save(folder,str(i),tails[i]) for i,c in enumerate(chapters)]
        target=encode(folder,files,'Training')
        assert abs(duration(target)-sum(secs))<.12
        encode(folder,files[:1],'Test')
        for i,q in enumerate(Q):
            a=Sequence()
            a.group(D if i<4 else P,.4,.56 if i<4 else .45)
            a.add(q,1.7)
            f=a.save(folder,'q'+str(i),10)
            encode(folder,[f],f'Q{i+1:02}')
        a=Sequence()
        a.group(D[:4],.4)
        a.add(Q[0],1.7)
        encode(folder,[a.save(folder,'example',1)],'Preview')
    payload=dict(sources=sources,dialogue=dialogue,passage=passage,questions=questions,focus=focus,
        dictation=dictation,mini=mini,titles=titles,instructions=instructions,starts=starts,secs=secs,points=points)
    (HERE/'timing.json').write_text(json.dumps(payload,ensure_ascii=False),encoding='utf8')
    page(payload)
def page(data):
    html=(HERE/'practice.html').read_text(encoding='utf8')
    html=html.replace('/*DATA*/',json.dumps(data,ensure_ascii=False).replace('<',r'\u003c'))
    html=html.replace('/*AUDIO*/',base64.b64encode((OUT/'Training.mp3').read_bytes()).decode())
    (OUT/'Practice.html').write_text(html,encoding='utf8')
    from notes import write_notes
    write_notes(data,OUT)
if __name__=='__main__':
    if '--page' in sys.argv:page(json.loads((HERE/'timing.json').read_text(encoding='utf8')))
    else:generate()
