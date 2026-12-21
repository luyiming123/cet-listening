# 每日听力

一套可用 GitHub Pages 托管的大学英语四、六级听力练习。打开首页选择日期即可开始，手机浏览器和电脑浏览器均可使用。

正式练习含首轮盲听、分段定位、短句听写、逐句跟读、短对话和复测。首轮与复测独立判分。练习页注明原题出处、改编范围及原创内容，配音使用合成语音。本项目为个人学习练习，与考试机构无隶属关系。

## 进度与隐私

正式练习将播放位置、选项和笔记保存在当前浏览器的本地存储中。不同设备各自保存记录。清除网站数据会清除进度。短对话试听不保存记录。静态网页包含解析和答案，适合自测。

## 本地预览

在仓库根目录执行 `python -m http.server 8080 --bind 127.0.0.1`，用浏览器打开 [本地首页](http://127.0.0.1:8080/)。

## 从示例生成练习

需要 Python 3.11、FFmpeg 和 FFprobe。先执行 `python -m pip install -r generator/requirements.txt`，再运行 `python generator/generate.py`。首次合成需要联网调用 Edge TTS。生成的 MP3、离线练习页和双语讲义保存在 generator/result。生成器以第一天的题稿为示例，使用美式女声 Ava 和男声 Andrew。

更换材料时同步调整 content.py 的长对话、短文和题目，activities.py 的分段范围和专项练习，以及 practice.html 和 notes.py 的题号、日期、来源。生成器不会自动选题。

将本项目生成的可信离线练习转换为网站页面时，运行以下命令并把日期、级别和训练重点改为新课内容。

```sh
python build.py generator/result 2026-12-21 四级强化 "同义替换 · 言外之意 · 干扰项辨析"
```

build.py 将整套音频从网页中拆出，生成 lessons 下的日期目录并更新 library.js。重复使用同一日期将更新该日期的页面。GitHub Pages 从 main 分支根目录发布。
