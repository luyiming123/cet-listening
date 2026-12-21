from lesson import *
focus=[
("Listen for what the woman concedes, then identify her original concern.","先记下女士同意的看法，再写出她原本关心的问题。",0,4),
("Separate what the coworkers actually said from what the man seems to feel.","分清同事实际说了什么，以及男士自己的感受。",4,8),
("Label the two periods of time. Listen for a condition attached to one of them.","写出两个时长分别指什么，哪个时长有附加条件？",8,13),
("Listen for a repeated action. How does the example affect the man's plans?","找出重复出现的行为，看看这个例子如何影响男士的计划。",13,17),
("Compare the two changes. Which measure stayed the same, and which outcome improved?","比较两次调整，记录保持不变的规定和得到改善的结果。",17,23)]
dictation=[
(0,"That new phone I showed you is finally back in stock.","上次给你看的那款新手机终于又有货了。"),
(3,"You just put down a deposit on your apartment.","你刚交了公寓押金。"),
(5,"Did somebody make a crack about it?","有人拿它开玩笑了吗？"),
(7,"I bet they're too busy checking their messages to notice.","我敢说他们忙着看消息，根本没注意到。"),
(8,"There's an introductory offer on purchases.","新用户刷卡消费有优惠。"),
(12,"Four months, assuming I can pick up a few extra shifts.","四个月，前提是我能多上几个班。"),
(15,"Her balance kept creeping up.","她的欠款一点点多了起来。"),
(17,"Yet the waiting list barely changed.","然而等候名单的长度几乎没变。"),
(19,"Returning it early meant making a special trip to the center during office hours.","提前归还意味着要在办公时间专程去一趟中心。"),
(21,"We kept the seven-day loan period.","我们保留了七天的借期。")]
mini=[
("Identify the concern behind the question. Say it without using the word expensive.","真正顾虑 · 不使用 expensive 复述说话人的顾虑",
[("M","Is the field trip too expensive? The department might be able to cover your ticket.","这次实地考察费用太高吗？系里也许可以承担你的票钱。"),
("W","I'd appreciate that. What I meant was, would we be back in time for my evening shift?","那就太感谢了。我的意思是，我们能及时赶回来上晚班吗？")],
"她接受帮助，但原本担心的是赶不上晚班。What I meant was 引出真实意图。"),
("Infer how the speaker felt from his actions. What changed his mind?","动作推断 · 男士之前是什么心情，又是什么让他改变了做法？",
[("W","I noticed you finally put your sketches up in the hallway. What took you so long?","我看到你终于把素描贴到走廊里了。怎么拖了这么久？"),
("M","I kept thinking mine would look amateurish. Then I saw the professor had put up a few unfinished pieces of her own.","我总觉得自己的作品显得不专业。后来我发现教授把她自己几幅没画完的作品也贴了出来。")],
"最初他缺乏自信。教授展示未完成的作品，让他觉得不完美也可以展出。"),
("Separate a deadline from an estimate. Retell the condition in your own words.","数字条件 · 分清截止期限和预计用时，再换一种说法复述条件",
[("M","So the repair shop promised to have your camera ready in two days?","所以维修店保证两天就能修好相机？"),
("W","That's their best guess if the part arrives today. The only thing they guaranteed was a loaner by Friday.","如果零件今天到，那是他们最乐观的估计。他们只保证周五前能给我一台备用机。")],
"两天修好附带条件。店方承诺的是周五前提供备用机。loaner 是临时借用的设备。"),
("Listen for a polite refusal. State what the speaker is still willing to do.","言外之意 · 听出委婉拒绝和对方仍愿意承担的事",
[("W","Could you take over the newsletter until we recruit another editor?","在招到新编辑之前，你可以接手简报吗？"),
("M","With two labs to run, I'd probably hold everyone up. I could proofread the final copy on Fridays, though.","我得负责两个实验室，恐怕会拖大家后腿。不过周五我可以校对定稿。")],
"男士婉拒全面接手，但句末 though 表明他提出了力所能及的替代方案。"),
("Distinguish the size of the audience from the number of visits. Explain what the figures mean.","辨析统计口径 · 区分来访人数与访问次数",
[("M","The gallery recorded twice as many visits this month. Did the new posters attract a whole new crowd?","画廊这个月的到访次数翻倍了。新海报吸引了很多新观众吗？"),
("W","Actually, the number of individual visitors hardly moved. The same students came back several times to finish their projects.","其实不同访客的人数几乎没变。同一批学生为了完成项目，反复来了好几次。")],
"visits 统计人次，individual visitors 统计不重复的人数。到访次数增加，并不意味着新增了很多观众。")]
