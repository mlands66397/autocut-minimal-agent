# autocut-minimal-agent

> 一条 prompt 让 Claude 自己写 Manim 代码 + 渲染成视频。5 个文件，10 分钟跑通。
>
> 视频教程：**AutoCut E01 — 搭一个会写 Manim 的最小 Agent**

## 这是什么

给它一句自然语言："来一段 15 秒的 GPT-6 解说，讲 200 万 token"——它会：

1. 调 Claude API 生成对应的 Manim Python 代码
2. 用 `manim` CLI 渲染成 mp4
3. 你拿到成片

完整流程 40 秒左右（主要耗时在 Manim 渲染）。

## 10 分钟跑通

```bash
git clone https://github.com/mlands66397/autocut-minimal-agent
cd autocut-minimal-agent

# 装依赖（需要 Python 3.10+）
pip install -r requirements.txt

# 系统也得装 manim 的 cairo/ffmpeg/pango 依赖
# macOS: brew install cairo pango ffmpeg
# Ubuntu: apt install libcairo2-dev libpango1.0-dev ffmpeg

# 配 API key
cp .env.example .env
# 编辑 .env，填入你的 ANTHROPIC_API_KEY

# 跑示例
python agent.py examples/prompt_gpt6.txt
```

成片会在 `output/media/videos/generated/.../output.mp4`。

## 架构

```
Prompt ─▶ Claude API ─▶ Manim 代码 ─▶ Manim 渲染 ─▶ output.mp4
```

5 个文件干这件事：

| 文件 | 作用 |
|------|------|
| `agent.py` | 主入口：读 prompt → 调 Claude → 写代码 → 跑 manim |
| `prompts/system.md` | 教 Claude 怎么写 Manim 代码（约束+风格） |
| `.env` | 你的 API key |
| `examples/prompt_gpt6.txt` | 示例 prompt |
| `examples/generated.py` | 真实 Claude 生成的 Manim 代码（可对照） |
| `examples/output.mp4` | 这段 prompt 生成的实际成片 |

## 能做 / 不能做

### ✅ 适合
- 科技解说类 15-30 秒动画
- 数据可视化（柱图/条形/对比）
- 图文信息图表
- 概念演示（流程图/架构图）

### ❌ 别碰
- 真人视频剪辑（Agent 不接素材）
- 复杂叙事（需要情感节奏）
- 长视频（>1 分钟，Claude 生成代码长度会断）
- 特定素材拼接（需要真实图片/视频）

## 它到底在干什么

别被 Agent 这名字骗了——它根本不懂什么是视频。它会的事情，是**写 Manim 代码**。

跟你在 Excel 里写公式一个道理。懂了这个你就明白：
- 它的能力上限 = Manim 能画什么
- 它的语义理解 = Claude 对 prompt 的 parse 能力
- 视频质量 = system prompt 的约束精度

想要更强？改 `prompts/system.md`。

## 下一步

- **E2**：Manim 全部能力（深挖）
- **E3**：Remotion 对比 —— 前端人的选择
- **E4**：FFmpeg 底层魔法
- **E5**：Agent 架构进阶：Planner / Executor / Critic
- **E6**：实战，从 0 剪一条 TikTok 爆款

视频在 [bilibili/抖音 @小白debug](https://...)（待填）。

## 许可

MIT。随便拿去改，署原作者就行。
