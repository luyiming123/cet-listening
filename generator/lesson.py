from content import *
from speech import *
import sys
from functools import lru_cache

HERE=Path(__file__).resolve().parent
CACHE=HERE/'cache'
OUT=HERE/'result'
VOICES={'M':'en-US-AndrewNeural','W':'en-US-AvaNeural'}
jobs={}
def clip(text,role='W',rate='-19%',pitch='+0Hz'):
    params=(text,VOICES[role],rate,pitch)
    key=hashlib.sha256('|'.join(params).encode()).hexdigest()[:24]
    path=CACHE/(key+'.mp3')
    jobs[path]=params
    return path
def prompt(s):return clip(s,'M','-16%')
def render_lines(rows):return [clip(t,r) for r,t,_ in rows]
def announce(i,n):
    numbers='one two three four five six seven eight nine ten'.split()
    label='Question' if n==1 else 'Question '+numbers[i]
    return clip(label+'. '+questions[i][0], 'W','-15%','+4Hz')
D,P=render_lines(dialogue),[clip(t,r,'-12%') for r,t,_ in passage]
Q=[announce(i,len(questions)) for i in range(len(questions))]
S=D+P
def register():
    return asyncio.run(prepare(jobs,CACHE))
