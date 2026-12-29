#!/usr/bin/env python3

import argparse

from tanka_input import read_tanka_blocks


def process_tanka_blocks(blocks):
    return [
        (count, title, english_title, author, generate_tanka_html(title, author, tanka))
        for count, (title, english_title, author, tanka) in enumerate(blocks, 1)
    ]


def generate_tanka_html(title, author, tanka):
    emoji_map = {
        "青野ゆらぎ": "🐕",
        "犬の注射": "💉",
        "domeki": "🏝️",
        "サラリーマン予想": "🏘️",
        "オルター堂": "🎸",
        "福住電": "💡",
        "東川夢物語": "🦷",
        "おざわ": "🧢",
        "江間あやせ": "🍳",
        "留留留": "🕯️",
        "彦凪　至": "🧭",
        "特上あいう": "🎠",
        "町田永久": "📌",
        "奥園": "🪴",
        "ヒミツー": "🤫",
        "冨岡正太郎": "🎺",
        "夕凪らこ": "🧊",
        "㐂子": "🍑",
        "宇佐田灰加": "🐇",
        "八谷のり": "🍞",
        "京野正午": "🕛",
        "三好しほ": "🫖",
        "福田六個": "🦟",
        "太朗千尋": "💻",
        "尾内甲太郎": "🪲",
        "神乃": "🦀",
        "高橋寧": "🎪",
        "織原禾": "⛪️",
        "鵺沼こもり": "🎩",
        "小西善仁": "🍊",
        "ゆるもちゆ": "🍡",
        "唯織明": "🖱️",
        "蛸": "🧝‍♂️",
        "新戸鴎二": "🐔",
        "ミスター・ジャングルジム, a.k.a. 永井文鳥": "🐦‍⬛",
        "nes": "🌇",
        "宇祖田都子": "🎈",
        "髙山准": "💺",
        "雀100": "😑",
        "真木轍": "🐈",
        "ほぐし水サワー": "🫗",
        "げきりん": "🐉",
        "児玉すだま": "👻",
        "山田やまめ": "🌀",
        "宇治川": "🥬",
        "木本公介": "🛝",
        "のい（noigashira）": "🌷",
        "再生": "▶️ ",
        "雨森百合子": "☔️",
        "マミ": "🌊",
        "やまぐちわたる": "🐪",
        "味爪もも": "💅",
        "田中記念館": "🌏",
        "魚石ひかり": "🐟",
        "黒田なな": "🐹",
        "池野飛魚": "♓️",
        "山本コヤ": "🦭",
        "まえり": "🌱",
        "鷺なみ子": "🪽",
        "ナクキザシ": "🌟",
        "小坂くれい": "🪿",
        "なかの": "🐢",
        "vol de M∀_beau(JP)": "👁️",
        "나": "🛣️",
        "兎田ファルク": "🐻‍❄️",
        "セブルス・スネイプ": "⚗️",
        "宇佐ふゆき": "🐇",
        "えりーぬ": "🛋️",
        "たんころぶ": "🥛",
        "太田葵": "🦋",
        "石川瑞希": "🔹",
        "音羽": "👶",
        "押田桧凪": "⛵️",
        "雨音依月": "🌙",
        "放棄未完": "🧹",
        "中村祐希": "🔑",
        "黄身塚つみき": "🐾",
        "遊佐裕": "🌿",
        "成町まりな": "📎",
        "浜塚ノカ": "🍥",
        "篠田留々家": "🦑",
        "孫浦一京": "🥝",
        "亀田巧": "📸",
        "くらやみお姉さん": "⬛",
        "しかくさんかく": "🔼",
        "伏見すず": "🦊",
        "夜片なぎ": "💠",
        "千邦歩": "🏃",
        "抹茶ダム": "🍵",
        "朝永瑤": "🪼",
        "三日月李衣": "✨",
        "光安在": "🐧",
        "半田基":"🍅",
        "遠藤ミサキ":"🍺",
        "田中毬音": "🧀",
        "かくサトウ": "🔭",
        "矢野光希": "🦒",
        "Motoshi": "☕",
        "ソウメンモドキ": "🫧",
        "あたくる": "🤯",
        "野和小麦": "🍩",
        "亡命ラニアン": "👊",
        "早坂": "🥾",
        "喰み": "☘️",
        "とても青い": "🟦",
        "三紙": "🫙",
        "柿の葉寿司100%": "🚌",
        "指物拓": "🎭",
        "風子": "📺",
        "わたえい": "🌡️",
        "わなざわ": "🪞",
    }
    emoji = emoji_map.get(author, "❓")

    tanka_lines = tanka.split("\n")
    tanka_main = "\n".join(f"<p>{line}</p>" for line in tanka_lines)
    tanka_summary = "<br />\n".join(tanka_lines)

    return f"""---
layout: post
title: {title}
image: /assets/images/ogp_default.png
author: {author}
category: {author}
emoji: {emoji}
---

<div class=\"tanka-area\"><div class=\"tanka\">
{tanka_main}</div></div>

---

<details open><summary>{title}</summary>
{tanka_summary}<br />
<br />
</details>

{author}
"""


def main():
    parser = argparse.ArgumentParser(description="短歌ページを生成する")
    parser.add_argument("input_file")
    parser.add_argument("date", help="YYYY-MM-DD")
    parser.add_argument("english_titles", nargs="+", help="入力順の英題（URL用スラッグ）")
    args = parser.parse_args()
    try:
        blocks = read_tanka_blocks(args.input_file, args.english_titles)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    date_str = args.date
    output_list = process_tanka_blocks(blocks)

    for count, title, english_title, author, output in output_list:
        output_filename = f"{date_str}-{english_title}.md"
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"出力ファイル: {output_filename}")


if __name__ == "__main__":
    main()
