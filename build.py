"""Turn an exported lesson into a static web page. No credentials required."""
import argparse, re, json, shutil, base64, math, subprocess
from pathlib import Path
from datetime import date

ROOT=Path(__file__).resolve().parent
manifest=ROOT/'library.js'

def duration(path):
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)]))
    return '%02d:%02d'%divmod(round(d),60)

def add(src,slug,level,focus):
    if slug not in ('pilot','mini'):
        assert date.fromisoformat(slug).isoformat()==slug
    target=ROOT/'lessons'/slug
    target.mkdir(exist_ok=True,parents=True)
    html=(src/'Practice.html').read_text(encoding='utf-8-sig')
    home='<div style="display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:13px;font-size:14px"><a href="../../index.html" style="color:#106354;text-decoration:none;font-weight:650">← 全部练习</a>'
    if slug=='mini':
        raw=html.split('const data=',1)[1].split(';\n',1)[0]
        obj=json.loads(raw)
        aud=obj.pop('audio')
        title='校园生活'
        count=len(aud)
        obj['title']=title+' · 短对话'
        obj['audio']=[f'Q{i+1:02}.mp3' for i in range(count)]
        for name,b in zip(obj['audio'],aud):
            (target/name).write_bytes(base64.b64decode(b,validate=True))
        html=html.replace(raw,json.dumps(obj,ensure_ascii=False)).replace("'data:audio/mpeg;base64,'+data.audio[i]","data.audio[i]")
        length=duration(src/'Day01.mp3')
        home+='<span>试听 · 本页不保存进度</span></div>'
    else:
        title=re.search(r'<h1>([^<]+)</h1>',html)[1].strip()
        payload=json.JSONDecoder().raw_decode(html.split('const d=',1)[1])[0]
        count=len(payload['questions'])
        assert count==5
        name='Training.mp3'
        length=duration(src/name)
        encoded=html.split("a.src='data:audio/mpeg;base64,",1)[1].split("';",1)[0]
        assert base64.b64decode(encoded,validate=True)==(src/name).read_bytes()
        shutil.copyfile(src/name,target/name)
        html=html.replace("data:audio/mpeg;base64,"+encoded,name)
        home+='<a href="Training.mp3" download="'+slug+'.mp3">下载整套 MP3</a><button id="clearProgress">重做本套</button></div>'
        html=html.replace('刷新或关闭页面会清空记录。','答题记录仅保存在本浏览器，可点上方按钮重做。').replace('刷新会清空记录。','进度自动保留在本浏览器。')
        html=html.replace('请使用浏览器打开本地 HTML 文件，或播放同目录中的 MP3。','音频加载失败，请检查连接后重试或下载 MP3。')
        storage="""
const saveKey='cet-practice:SLUG';
let previous={},lastWritten=-1;
try{
 previous=JSON.parse(localStorage.getItem(saveKey))||{};
 if(previous.picks){Object.assign(picks,previous.picks);Object.assign(locked,previous.locked);Object.assign(notes,previous.notes)}
}catch{}
function saveProgress(){
 try{
   const time=a.readyState?a.currentTime:(previous.time||0);
   localStorage.setItem(saveKey,JSON.stringify({time,picks,locked,notes}));
 }catch{$('notice').textContent='当前浏览器无法保存练习进度。'}
}
window.addEventListener('pagehide',saveProgress);
document.addEventListener('input',saveProgress);
document.addEventListener('click',e=>{if(e.target.closest('.pick,#submit'))saveProgress()});
a.addEventListener('pause',saveProgress);
a.addEventListener('timeupdate',()=>{
 const now=Math.floor(a.currentTime/4);
 if(!a.paused && now!==lastWritten){saveProgress();lastWritten=now}
});
a.addEventListener('loadedmetadata',()=>{
 if(previous.time>0 && previous.time<a.duration-1){a.currentTime=previous.time;tick()}
},{once:true});
$('clearProgress').onclick=()=>{
 if(!confirm('清除本套在此浏览器的答题记录、笔记和播放进度？'))return;
 a.pause();a.currentTime=0;
 for(const k of [0,5]){picks[k].fill('');locked[k]=false}
 for(const k in notes)delete notes[k];
 previous={};show(0);tick();window.scrollTo(0,0);
 try{localStorage.removeItem(saveKey)}catch{}
};
""".replace('SLUG',slug)
        storage+="""
async function loadTrack(){
 const file='Training.mp3';
 try{
   if(location.protocol.startsWith('http')){
     const response=await fetch(file,{method:'HEAD'});
     if(response.ok && response.headers.get('accept-ranges')!=='bytes'){
       $('notice').textContent='正在加载音频以支持分段播放…';
       const data=await fetch(file);
       if(data.ok){a.src=URL.createObjectURL(await data.blob());return}
     }
   }
 }catch{}finally{$('notice').textContent=''}
 a.src=file;
}
function seekTo(t,autoplay){
 previous.time=t;
 const move=()=>{a.currentTime=t;tick();saveProgress();if(autoplay)play()};
 if(a.readyState)move();
 else a.addEventListener('loadedmetadata',move,{once:true});
}
"""
        html=html.replace("a.src='Training.mp3';",storage+"\nloadTrack();")
        html=html.replace("a.currentTime=Number(b.dataset.time);tick();play();","seekTo(Number(b.dataset.time),true);")
        html=html.replace("a.currentTime=Number(e.target.value);tick()","seekTo(Number(e.target.value),false)")
    html=html.replace('<main>','<main>'+home,1)
    assert 'data:audio' not in html and 'file:///' not in html and len(html)<300000
    (target/'index.html').write_text(html,encoding='utf8')
    entries=json.loads(manifest.read_text(encoding='utf8').split('=',1)[1].rstrip(';\n')) if manifest.exists() else []
    listing={item['id']:item for item in entries}
    listing[slug]=dict(id=slug,title=title,count=count,duration=length,focus=focus,level=level)
    entries=sorted(listing.values(),key=lambda i:(i['id'].startswith('20'),i['id']),reverse=True)
    manifest.write_text('const library='+json.dumps(entries,ensure_ascii=False,indent=2)+';\n',encoding='utf8')
    print(slug,length,count)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',type=Path)
    p.add_argument('id')
    p.add_argument('level')
    p.add_argument('focus')
    args=p.parse_args()
    add(args.source,args.id,args.level,args.focus)
