"""정사각형 조각(2칸, 3칸, 테트리스 5종)과 그 조각에 맞닿은(변을 공유하는) 칸을 그린다.

실행: python tetris_adjacency.py
결과: OUT_DIR 폴더에 아래 그림들이 만들어진다(같은 이름이 있으면 덮어씀).
      two-adjacent.png, three-adjacent.png,
      tetris_I.png, tetris_O.png, tetris_T.png, tetris_S.png, tetris_L.png
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # 창을 띄우지 않고 파일로만 저장
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# (파일 이름, 제목에 쓸 이름, 정사각형들의 (열, 행) 좌표). 행은 위쪽이 큰 값.
FIGURES = [
    ("two-adjacent", "두 칸", [(0, 0), (1, 0)]),
    ("three-adjacent", "세 칸", [(0, 0), (1, 0), (2, 0)]),
    ("tetris_I", "I", [(0, 0), (1, 0), (2, 0), (3, 0)]),
    ("tetris_O", "O", [(0, 0), (1, 0), (0, 1), (1, 1)]),
    ("tetris_T", "T", [(0, 0), (1, 0), (2, 0), (1, 1)]),
    ("tetris_S", "S", [(0, 0), (1, 0), (1, 1), (2, 1)]),
    ("tetris_L", "L", [(0, 0), (1, 0), (2, 0), (2, 1)]),
]

PIECE_COLOR = "#4C78A8"
NEIGHBOR_COLOR = "#F2B134"
GRID_COLOR = "#BBBBBB"
MARGIN = 1  # 조각 둘레에 보여 줄 여분의 칸 수

# 그림이 저장될 폴더(블로그 이미지 폴더). 없으면 만든다.
OUT_DIR = Path(r"D:\repos\govin08.github.io\images\2026-12-26-tetris_adjacency")


def neighbors(cells):
    """조각의 정사각형과 변을 공유하는 칸들(조각 자신은 제외)."""
    cells = set(cells)
    result = set()
    for x, y in cells:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            p = (x + dx, y + dy)
            if p not in cells:
                result.add(p)
    return result


def draw(name, cells, path):
    cells = set(cells)
    near = neighbors(cells)

    xs = [x for x, _ in cells]
    ys = [y for _, y in cells]
    x0, x1 = min(xs) - MARGIN, max(xs) + MARGIN
    y0, y1 = min(ys) - MARGIN, max(ys) + MARGIN

    fig, ax = plt.subplots(figsize=((x1 - x0 + 1) * 0.9, (y1 - y0 + 1) * 0.9 + 0.6))

    for x in range(x0, x1 + 1):
        for y in range(y0, y1 + 1):
            if (x, y) in cells:
                color = PIECE_COLOR
            elif (x, y) in near:
                color = NEIGHBOR_COLOR
            else:
                color = "white"
            ax.add_patch(
                Rectangle((x, y), 1, 1, facecolor=color, edgecolor=GRID_COLOR, linewidth=1.2)
            )

    # 맞닿은 칸에 1, 2, ... 번호를 붙여 몇 칸인지 세기 쉽게 한다.
    for i, (x, y) in enumerate(sorted(near, key=lambda p: (-p[1], p[0])), start=1):
        ax.text(x + 0.5, y + 0.5, str(i), ha="center", va="center", fontsize=11, color="#333333")

    # 조각(테이블)의 정사각형에 a, b, c, (d) 이름 붙이기: 위 행부터, 왼쪽부터
    for i, (x, y) in enumerate(sorted(cells, key=lambda p: (-p[1], p[0]))):
        ax.text(x + 0.5, y + 0.5, chr(ord("a") + i), ha="center", va="center",
                fontsize=15, fontweight="bold", color="white")

    # 조각의 바깥 테두리를 굵게
    for x, y in cells:
        ax.add_patch(
            Rectangle((x, y), 1, 1, facecolor="none", edgecolor="#1F3A5F", linewidth=2)
        )

    ax.set_xlim(x0, x1 + 1)
    ax.set_ylim(y0, y1 + 1)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"{name}: 맞닿은 칸 {len(near)}개", fontsize=13)

    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)


def main():
    # 한글 글꼴(Windows 기본: 맑은 고딕)
    plt.rcParams["font.family"] = "Malgun Gothic"
    plt.rcParams["axes.unicode_minus"] = False

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for stem, label, cells in FIGURES:
        path = OUT_DIR / f"{stem}.png"
        draw(label, cells, path)
        print(f"{label}: 맞닿은 칸 {len(neighbors(cells))}개 -> {path}")


if __name__ == "__main__":
    main()