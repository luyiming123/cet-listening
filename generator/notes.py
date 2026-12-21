from drills import *
def stamp(t):return '%02d:%02d'%divmod(int(t),60)
def write_notes(d,out):
    buf=['# 12 月 21 日 · 四级强化 01　换手机之前\n\n同义替换、言外之意与干扰项辨析。首轮只看选项，复测后再翻到解析。','','总时长 '+stamp(sum(d['secs'])+.5)+'，含作答、听写、跟读和复述时间。首轮与复测使用相同五题。','',
         '第 1–4 题保留 2024 年 12 月四级第一套 Section B 第 8–11 题英文题干。对话和选项改写，音频重新合成。第 5 题与专项短对话为原创。','',
         '## 时间表','']
    for i,t in enumerate(titles):
        buf.extend([f"- {stamp(d['starts'][i])}　{t}　{instructions[i][1]}"])
    buf.extend(['','## 听前选项','','首轮　①____ ②____ ③____ ④____ ⑤____　　复测　①____ ②____ ③____ ④____ ⑤____',''])
    for i,q in enumerate(questions):
        buf.extend(['### 第 '+str(i+1)+' 题　'+('原卷第 '+str(i+8)+' 题' if i<4 else '原创短文'),''])
        buf.extend([f'- {c}. {o[0]}' for c,o in zip('ABCD',q[4])]+[''])
    buf.extend(['## 精听任务','']+[f"- {stamp(t)}　{f[1]}" for t,f in zip(d['points'][1],focus)]+['','## 听写记录','']+[f"- {stamp(t)}　{j+1}. ______________________________" for j,t in enumerate(d['points'][2])])
    buf.extend(['','---','','# 听后核对','','## 原题出处','','第 1–2 题英文题干据新东方在线，第 3–4 题据懒笔记。链接含答案。','']+[f'- [{s}]({url})' for s,url in sources])
    def lines(items):
        for r,e,z in items:buf.extend(['**'+('男' if r=='M' else '女')+'**　'+e+'  ',z,''])
    for name,items in [('长对话',dialogue),('短文理解',passage)]:
        buf.extend(['','## '+name,'']);lines(items)
    for i,(q,z,key,skill,options,why) in enumerate(questions):
        buf.extend([f'### Question {i+1} · {skill}', '',q+'  ',z,'']+[f'- {l}. {e}　{c}' for l,(e,c) in zip('ABCD',options)]+['',f'**答案 {key}**　{why}',''])
    buf.extend(['## 听写参考',''])
    for j,(_,t,z) in enumerate(dictation):buf.extend([f'{j+1}. {t}　{z}',''])
    buf.extend(['## 短对话迁移',''])
    for j,(e,z,rows,why) in enumerate(mini):
        buf.extend([f"### {stamp(d['points'][4][j])}　{z}",'',e,'']);lines(rows);buf.extend([why,''])
    buf.extend(['## 环节提示语',''])
    for i,(e,z) in enumerate(instructions):
        buf.extend([f'**{titles[i]}**　{e}  ',z,''])
        if i==1:
            for t,zh,*_ in focus:buf.extend([t+'  ',zh,''])
    buf.extend([campus+'  ','接下来请听通知。','',finish+'  ','本次练习结束。比较两次选择，复习遗漏的细节。'])
    (out/'Review.md').write_text('\n'.join(buf),encoding='utf-8-sig')
