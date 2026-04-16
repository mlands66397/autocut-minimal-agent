# 原理说明（对应视频 s08）

## 一句话

**Agent 不懂视频，它会写 Manim 代码。**

## 展开

传统剪视频是"操作时间线"——你拖素材、加转场、裁剪长度，每一帧都是你 manual 决定的。

程序化剪视频（Manim/Remotion）是"操作代码"——你写 `Text("hello")`、`self.play(FadeIn(t))`，让代码去画帧。

AI Agent 剪视频是"操作代码生成"——你说一句话，LLM 帮你写代码。然后代码去画帧。

```
你         →  "一段 GPT-6 解说"
Claude     →  from manim import * ... self.play(FadeIn(t))
Manim      →  render to mp4
```

三层之间的翻译关系：
- 层 1→2：自然语言到代码（Claude 的强项）
- 层 2→3：代码到帧（Manim 的数学引擎）

## 为什么能成

因为 Manim 已经把"视觉效果"抽象成了**有限的 API**——所有想做的动画，本质是对 `Text` / `Rectangle` / `Circle` / `Line` 调 `self.play(FadeIn/Transform/GrowFromEdge/...)`。

Claude 不需要懂"如何讲一个好故事"——它只需要能**把自然语言 map 到 Manim 的 API 调用**。这件事它非常擅长。

## 能力边界

边界 = Manim 能画什么 × Claude 理解得多好。

- **Manim 画不出来的**（真人/复杂素材/情感节奏） → Agent 也做不出
- **Claude 理解不准的**（模糊的美学要求/隐喻） → 需要你把 prompt 写得更具体

想突破边界？
- 换 Manim 为 Remotion（拿到完整 React 生态）
- 换 Claude 为多 Agent 协作（一个规划，一个写代码，一个做 QA）

这是 E5 / E6 要讲的。
