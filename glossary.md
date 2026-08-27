# 术语表

两部分各管一段：**whisper prompt 词条**（提前喂给 ASR，脚本自动读）+ **错误→正解对照表**（每次任务按自己的 ground truth 现场扩充）。

铁律：**别塞没把握的"纠正"**。看得见（画面/文档里白纸黑字）才进表，看不见的宁可不动。**正解 > 猜测。**

---

## whisper prompt 词条

`transcribe.py` 会读取下面标记块之间的内容，拼成 whisper 的 `--prompt`。换领域时在这里增删术语即可（保留标记注释）。

<!-- WHISPER-PROMPT-START -->
中文 AI/技术分享转录。术语：
prompt/context/loop engineering, harness, skills, multi-agent, agent, RAG, rerank, chunk,
OpenClaw, Nanobrowser, Hermes Agent, LangChain, Terminal-Bench, GPT-5.2 Codex, Grok, xAI,
Vercel AI SDK, Claude, Codex, Anthropic, OpenAI, Google AI Studio, cron job, codebase,
context creation, sandbox, 超级个体, 护城河, 沙箱,
Herdr, tmux, Cumora, Manus, LangGraph, DeepSeek, multi-agent, spawn, sub-agent,
orchestration tax, worktree, workspace, AGENTS.md, CLAUDE.md, TDD, Intercom, Mixpanel。
<!-- WHISPER-PROMPT-END -->

> 换成做会议纪要/播客时，把上面替换成本次的专有名词（人名、产品名、项目代号、行业黑话）。

---

## 错误 → 正解对照表

ASR 高频错误。**以 ground truth（画面/文档）为准**，每次任务按需扩充。下面是一次 AI 技术分享攒下的样例，可作起点，但新任务务必用自己的来源重建：

```
小灯/小登 → 小登(网络用语,保留,别改成"小白")
a卷/a 卷/啊卷 → Agent
lob engineering/engineerary → loop engineering
影子(如"那其实影子就是") → 删该噪音词
杀翔/跑杀翔 → 沙箱(看画面确认)
Verso/ASD → Vercel AI SDK
long chain → LangChain
gbt5.2 → GPT-5.2 Codex
group → Grok
提论词 → 提示词
kodex → Codex
搅手架 → 脚手架
锤类 → 垂类
信息解放 → 信息差
成长逼分 → 成长闭环
能力院签 → 能力跃迁
全战 → 全栈
Clark → Claude
参数对不起 → 参数对不上
B缘 → 闭源
体力(指RSS阅读器语境) → 视画面定(可能"Feedly"也可能"体力活", 别硬猜)
```

> 经验：曾误写"体力→Feedly"误导校正 agent，幸亏敌对验证关看画面纠回"体力活"。再次强调：画面 > 猜测。

### 标准写法（拿不准时统一成这些）

prompt / context / loop engineering、harness、skills、multi-agent、agent、RAG、rerank、chunk、
LangChain、Vercel AI SDK、Claude、Codex、Anthropic、OpenAI、Google AI Studio、cron job、
codebase、context creation、超级个体、护城河、沙箱。
