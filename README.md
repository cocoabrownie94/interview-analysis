# interview-analysis

> Interview post-mortem & prep skill for AI agents — turn an interview recording into a structured, actionable review.

给 AI Agent（Claude Code / WorkBuddy / Cursor 等支持 skill 的客户端）用的**面试复盘技能**。

把「面试录音 + 岗位 JD + 简历」三件套，转成一份可执行的复盘报告：

```
本地转写录音 → 逐题诊断回答 → 给出优化示范 → 分析面试官 → 反哺简历与后续准备
```

也可以反向用：只有 JD + 简历时，生成定制自我介绍 + 押题清单 + 答题框架。

---

## 它解决什么问题

面试完，人往往只记得「感觉不好」或「感觉还行」，但说不出具体哪里不好、下次怎么改。这个 skill 把模糊的感觉变成可查的证据：

| 痛点 | 这个 skill 怎么做 |
|------|------------------|
| 复盘全凭印象，记不清自己说了什么 | 本地转写全文，逐题引用**原话**诊断，不讲空话 |
| 不知道该怎么答更好 | 每题给一版可直接练习的**优化示范**（口语化、1.5–3 分钟） |
| 听不懂面试官的态度 | 从追问密度、反馈信号反推考察重点与通过概率 |
| 简历和口头说法对不上 | 交叉核对，输出**数字口径总表**，锁定唯一值 |
| 下次面试还是踩同样的坑 | 沉淀「高频追问清单」「待补强故事清单」「话术库」 |
| 准备了但面试时想不起来讲 | 复盘里单列「准备了但没讲」，并给每个故事标**挂钩点** |

## 核心方法

- **四维回答评估**：STAR 完整度 / 金字塔结构 / 数据支撑 / 分点逻辑
- **面试官分析**：角色判断（HR / 业务 / 交叉 / 高管）、专业度信号、正反向反馈信号
- **金句与情报提取**：把面试官口中的行业判断、考察标准、后续流程摘出来复用
- **反哺机制**：结论必须落到「简历改哪句 / 补哪个故事 / 下次怎么说」

## 安装

```bash
git clone <this-repo> ~/.claude/skills/interview-analysis
# 或你所用客户端的 skills 目录
```

### 转写环境（仅 Apple Silicon 支持）

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# whisper 需要 ffmpeg；用 imageio-ffmpeg 的静态二进制，不动系统环境
FFMPEG_BIN=$(python -c "import imageio_ffmpeg; print(imageio_ffmpeg.get_ffmpeg_exe())")
ln -sf "$FFMPEG_BIN" .venv/bin/ffmpeg
```

> **中国大陆网络**：`pip` 官方源可能极慢，加 `-i https://pypi.tuna.tsinghua.edu.cn/simple`；模型下载设置 `HF_ENDPOINT=https://hf-mirror.com HF_HUB_DISABLE_XET=1`。

### 非 Apple Silicon 平台

`scripts/transcribe.py` 基于 **mlx-whisper**（苹果芯片加速），Intel Mac / Windows / Linux 用不了。替代方案：

- `faster-whisper`（跨平台，CPU 可用）
- `openai-whisper`
- 任何本地 ASR 工具，只要输出带时间戳的逐段文字即可 —— 本 skill 只要求 transcript 格式为 `[HH:MM:SS] 文本`

## 使用

在支持 skill 的客户端里，直接说：

```
用 interview-analysis 复盘这场面试，录音在 xxx.m4a，JD 和简历见附件
```

或准备场景：

```
根据这份 JD 和我的简历，生成自我介绍和押题清单
```

skill 会依次执行：收集输入 → 本地转写 → JD/简历映射 → 逐题诊断 → 面试官分析 + 金句提取 → 产出复盘报告。

## 隐私

- **录音不上传**：转写完全在本地完成，不经过任何云端 API
- **转写稿留在本地**：脚本只把结果写到本地文件，stdout 只打印统计信息
- **不含任何凭证**：本仓库不内置任何平台的 API key、token、账号信息
- `.gitignore` 已默认排除音频、转写稿、简历等敏感文件

## 目录结构

```
interview-analysis/
├── SKILL.md                          # 技能定义与工作流
├── scripts/
│   └── transcribe.py                 # 本地 whisper 转写
├── references/
│   ├── analysis-framework.md         # 四维评估 / 题型策略 / 面试官分析 / 纠偏表
│   └── report-template.md            # 复盘报告结构模板
├── requirements.txt
└── LICENSE
```

## 适用范围与局限

**适用**：行为面试、专业面、HR 面、主管面、交叉面、终面的复盘与准备。

**局限**：

- 脚本不做**说话人分离**，面试官 / 候选人角色需在分析阶段按语义推断
- 转写质量依赖音频清晰度与口音，术语误识别需人工纠偏（`analysis-framework.md` 附纠偏表）
- 面试结果由多方面决定，本 skill 的判断是基于语言的**概率推断**，不等于最终结果

## License

MIT
