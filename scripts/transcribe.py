#!/usr/bin/env python3
"""
双引擎转录: FunASR(中文+逐字时间戳, 负责对齐) + 可选 whisper(英文术语参照)。
FunASR 中文口语强、给逐字时间戳; 但英文术语差(Agent->"a卷")。whisper-large-v3 英文准。
两者 + 正交信息源做的术语正解, 交给 LLM 多 agent 三方还原最准文本。

用法:
  python3 transcribe.py audio.wav            # 只跑 FunASR -> funasr_result.json
  python3 transcribe.py audio.wav --whisper  # 额外打印配好术语的 whisper 命令

whisper 的术语 prompt 自动从同目录上层的 glossary.md 读取
(标记块 <!-- WHISPER-PROMPT-START --> ... <!-- WHISPER-PROMPT-END --> 之间的内容)。
依赖: pip install funasr torch torchaudio modelscope
"""
import sys, os, json, re

DEFAULT_GLOSS = ("中文技术分享转录。术语: prompt/context/loop engineering, harness, skills, "
                 "multi-agent, agent, RAG, rerank, chunk, LangChain, Vercel AI SDK, Claude, "
                 "Codex, Anthropic, OpenAI, cron job, codebase, sandbox。")

def load_gloss():
    """从 glossary.md 的标记块读 whisper 术语 prompt; 读不到就用默认。"""
    here = os.path.dirname(os.path.abspath(__file__))
    for path in (os.path.join(here, '..', 'glossary.md'),
                 os.path.join(here, 'glossary.md')):
        if os.path.exists(path):
            txt = open(path, encoding='utf-8').read()
            m = re.search(r'<!--\s*WHISPER-PROMPT-START\s*-->(.*?)<!--\s*WHISPER-PROMPT-END\s*-->',
                          txt, re.S)
            if m:
                # 去掉代码围栏与多余空白, 压成单行 prompt
                body = re.sub(r'```\w*', '', m.group(1))
                return ' '.join(body.split())
    return DEFAULT_GLOSS

def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    wav = sys.argv[1]
    from funasr import AutoModel
    m = AutoModel(model="paraformer-zh", vad_model="fsmn-vad", punc_model="ct-punc",
                  disable_update=True)
    res = m.generate(input=wav, batch_size_s=300, sentence_timestamp=True)
    r = res[0]
    sents = [{'text': s.get('text', ''), 'start': s.get('start', 0), 'end': s.get('end', 0),
              'ts': s.get('timestamp', [])} for s in r.get('sentence_info', [])]
    json.dump({'sentences': sents}, open('funasr_result.json', 'w'), ensure_ascii=False)
    print(f"FunASR: {len(sents)} 句 -> funasr_result.json")
    if '--whisper' in sys.argv:
        gloss = load_gloss()
        print("\n英文术语参照, 另跑 whisper(whisper.cpp large-v3, 同一份音频):")
        print(f'  whisper-cli -m ~/whisper-models/ggml-large-v3.bin -f {wav} -l zh -osrt '
              f'-of whisper_ref --prompt "{gloss}"')

if __name__ == '__main__':
    main()
