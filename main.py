"""Your Mom's Most Repeated Line 参赛入口。

把妈妈每次打电话开口必说的那句话写入输出文件，不带尾换行。
这句话就是她原话原样：先问吃饭、再问钱够不够、最后必叮嘱穿秋裤，
“别只要风度不要温度”是她二十年没变过的收尾。
"""

from pathlib import Path

# 妈妈每次来电的开场白原话：吃饭、钱、秋裤，三连问一个不少。
LINE = "喂，是我，吃饭了没有？钱够不够花？秋裤穿上，别只要风度不要温度，冻感冒了可别找我哭！"


def _check(text: str) -> None:
    """校验文案是否符合比赛要求：非空、单行、1–200 字符。"""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1 to 200 characters")


def main() -> None:
    _check(LINE)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
