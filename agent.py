#!/usr/bin/env python3
"""
autocut-minimal-agent — 一条 prompt 让 Claude 写 Manim 代码并渲染成视频

用法:
    python agent.py "来一段 15 秒的 GPT-6 解说，讲 200 万 token"
    python agent.py examples/prompt_gpt6.txt
"""
import os
import subprocess
import sys
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT_PATH = Path(__file__).parent / "prompts" / "system.md"
OUTPUT_DIR = Path(__file__).parent / "output"


def read_prompt(arg: str) -> str:
    """如果参数是文件路径就读文件，否则当作 prompt 直接用。"""
    p = Path(arg)
    if p.is_file():
        return p.read_text(encoding="utf-8").strip()
    return arg


def generate_manim_code(user_prompt: str) -> str:
    """调用 Claude API，让它根据 prompt 生成可运行的 Manim 代码。"""
    client = Anthropic()
    system = SYSTEM_PROMPT_PATH.read_text(encoding="utf-8")

    print("[Agent] Calling Claude Sonnet 4.6...")
    resp = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=4000,
        system=system,
        messages=[{"role": "user", "content": user_prompt}],
    )

    code = resp.content[0].text
    # 简单提取代码块（如果 Claude 用 ``` 包裹的话）
    if "```python" in code:
        code = code.split("```python", 1)[1].split("```", 1)[0].strip()
    elif "```" in code:
        code = code.split("```", 1)[1].split("```", 1)[0].strip()
    return code


def render_manim(code: str, scene_name: str = "AutoScene") -> Path:
    """把 code 写入临时文件并用 manim CLI 渲染。"""
    OUTPUT_DIR.mkdir(exist_ok=True)
    tmp_script = OUTPUT_DIR / "generated.py"
    tmp_script.write_text(code, encoding="utf-8")

    print(f"[Agent] Rendering Manim scene: {scene_name}")
    cmd = [
        "manim", "render",
        str(tmp_script), scene_name,
        "-qh", "--fps", "30",
        "--media_dir", str(OUTPUT_DIR / "media"),
        "-o", "output.mp4",
    ]
    subprocess.run(cmd, check=True)

    out_mp4 = OUTPUT_DIR / "media" / "videos" / "generated" / "1080p30" / "output.mp4"
    # Manim 输出路径可能有 810p30 / 1080p30 差异
    if not out_mp4.exists():
        alt = list((OUTPUT_DIR / "media" / "videos" / "generated").rglob("output.mp4"))
        if alt:
            out_mp4 = alt[0]
    return out_mp4


def find_scene_class(code: str) -> str:
    """从代码里找 Scene 类名。"""
    import re
    m = re.search(r"class\s+(\w+)\s*\(\s*Scene\s*\)", code)
    return m.group(1) if m else "AutoScene"


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)

    if not os.getenv("ANTHROPIC_API_KEY"):
        print("[ERROR] 请配 .env 里的 ANTHROPIC_API_KEY")
        sys.exit(1)

    user_prompt = read_prompt(sys.argv[1])
    print(f"[Agent] Prompt: {user_prompt}")

    code = generate_manim_code(user_prompt)
    scene = find_scene_class(code)
    print(f"[Agent] Code generated ({len(code.splitlines())} lines), "
          f"scene: {scene}")

    output = render_manim(code, scene)
    print(f"\n[Agent] Done → {output}")


if __name__ == "__main__":
    main()
