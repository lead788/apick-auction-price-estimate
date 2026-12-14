#!/usr/bin/env python3
"""경매 예상 낙찰가 추정표 — 사건번호·법원으로 같은 조건 매각 통계 기반의 예상 낙찰가 범위(하한·중간·상한)와 낙찰 확률을 표로 만듭니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
