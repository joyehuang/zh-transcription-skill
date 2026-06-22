# accurate-transcription

把中文音频/视频**高精度**转成带时间戳的文本（会议、分享、播客、讲座、访谈、录屏、语音备忘）。一个用于 [Claude Code](https://docs.claude.com/en/docs/claude-code) 的 skill。

> 核心不是"找个更强的模型"，而是**让多个会犯不同错误的信息源互相纠正**——尤其是专有名词，靠"取证"而不是"靠上下文猜"。

## 方法

| 信息源 | 强 | 弱 |
|--------|----|----|
| **FunASR** (paraformer-zh) | 中文口语、标点、**逐字时间戳** | 英文术语（Agent→"a卷"） |
| **whisper-large-v3** + 术语 prompt | 英文术语、长句 | 中文略逊、时间戳粗 |
| **正交信息源**（画面OCR / 议程 / 文档 / codebase） | 专有名词**正解**（ground truth） | 只覆盖该来源出现过的词 |

流程：**FunASR 定文本+时间轴 → whisper 补英文 → 正交源定术语 → 多 agent 三方对照还原 + 敌对验证 → 保守校读**。

全程**本地推理，音频不外传**（FunASR 模型来自 ModelScope、whisper.cpp 本地跑，仅首次下模型联网）。

## 安装

skills.sh：

```bash
npx skills add joyehuang/zh-transcription-skill
```

或手动放进 Claude Code 的 skills 目录：

```bash
git clone https://github.com/joyehuang/zh-transcription-skill.git \
  ~/.claude/skills/accurate-transcription
```

依赖：

```bash
brew install ffmpeg whisper-cpp
pip3 install funasr torch torchaudio modelscope
# whisper 模型: 下载 ggml-large-v3.bin 到 ~/whisper-models/
```

## 用法

进了 Claude Code 后，直接说"帮我转录这段录音 / 把这个分享整理成文字稿"即可触发。手动跑双引擎脚本：

```bash
ffmpeg -y -i 输入.mp4 -vn -ac 1 -ar 16000 -c:a pcm_s16le audio.wav
python3 scripts/transcribe.py audio.wav --whisper   # 出 funasr_result.json + 打印 whisper 命令
```

## 结构

```
SKILL.md                      方法论 + 流程 + 触发条件
glossary.md                   术语表（whisper prompt 词条 + 错误→正解对照 + 维护规则）
scripts/transcribe.py         双引擎转录脚本（从 glossary.md 读术语 prompt）
references/ground-truth.md    怎么从画面/文档/codebase 取正交正解
references/reconciliation.md  多 agent 三方对照 + 敌对验证 + 保守校读提示词
```

## 术语表维护

`glossary.md` 分两块：whisper prompt 词条（通用底料）+ 错误→正解对照表（每次任务按自己的 ground truth 重建）。
铁律：**别塞没把握的"纠正"。正解 > 猜测。**

## License

MIT
