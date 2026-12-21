from activities import *
titles=['首轮盲听','分段定位','短句听写','逐句跟读','短对话迁移','整组复测']
instructions=[
("Part one. Look over the choices. Listen to the conversation and answer questions one through four. Then listen to a campus announcement and answer question five.","先预览选项。长对话对应第 1 至 4 题，校园通知对应第 5 题。"),
("Part two. Listen again, one section at a time. Use the pause after each section to jot down the words that support your choice.","按段复听。利用停顿记下支持你选择的词句。"),
("Part three. Take out a pen. You'll hear ten short extracts twice each. Write down exactly what you hear. Pay attention to small words and contractions.","准备纸笔。每个片段读两遍，逐字听写，留意小词和缩读。"),
("Part four. Repeat each line during the pause. Try to match the speaker's stress and rhythm. If a line is long, repeat the last part first.","在停顿时模仿重音和节奏。太长的句子可以先跟读后半句。"),
("Part five. Here are five new conversations. Listen once, retell the key detail aloud, then listen again to check. These are practice drills. You don't need to choose an answer.","听五组新对话，第一次听后口头复述重点，再听一遍自查。本环节不计分。"),
("Part six. Put your notes aside. Listen one more time and make a fresh choice for each question.","收起笔记，独立重做五题。")]
campus="Now listen to the announcement."
finish="That completes the practice session. Compare your two sets of answers, and review any details you missed."
intro=[prompt(t) for t,_ in instructions]
p5=prompt(campus)
end=prompt(finish)
cues=[prompt(t) for t,*_ in focus]
excerpts=[clip(t,(dialogue+passage)[i][0],'-21%') for i,t,z in dictation]
pairs=[(prompt(t),render_lines(rows)) for t,_,rows,_ in mini]

if __name__=='__main__': register()
