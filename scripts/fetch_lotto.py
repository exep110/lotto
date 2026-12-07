#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
동행복권에서 로또 6/45 전 회차 당첨번호를 받아 data/lotto.json 으로 저장한다.
GitHub Actions 가 매주 실행한다. 받아온 데이터가 이상하면 저장하지 않고 실패한다.

저장 형식: 회차당 한 줄
  [회차, "추첨일", [번호 6개], 보너스, 1등 당첨자 수, 5등 당첨자 수, 총 판매액, 4등 당첨자 수]
  (당첨자 수·판매액을 응답에서 찾지 못하면 null)
"""

import json
import sys
import urllib.request
from pathlib import Path

API_URL = "https://www.dhlottery.co.kr/lt645/selectPstLt645Info.do?srchLtEpsd=all"
OUT = Path(__file__).resolve().parent.parent / "data" / "lotto.json"


def number(value):
    """'1,234' 같은 문자열도 숫자로. 없으면 None."""
    if value is None:
        return None
    text = "".join(ch for ch in str(value) if ch.isdigit() or ch in ".-")
    if not text:
        return None
    try:
        result = float(text)
    except ValueError:
        return None
    return int(result) if result.is_integer() else result


def parse(payload):
    data = payload.get("data", payload) if isinstance(payload, dict) else payload
    rows = data.get("list") if isinstance(data, dict) else data
    if not isinstance(rows, list) or not rows:
        raise ValueError("응답에서 회차 목록(data.list)을 찾지 못했습니다.")
    draws = []
    for row in rows:
        ymd = "".join(ch for ch in str(row["ltRflYmd"]) if ch.isdigit())
        draws.append([
            int(row["ltEpsd"]),
            f"{ymd[:4]}-{ymd[4:6]}-{ymd[6:8]}",
            sorted(int(row[f"tm{i}WnNo"]) for i in range(1, 7)),
            int(row["bnsWnNo"]),
            number(row.get("rnk1WnNope")),
            number(row.get("rnk5WnNope")),
            number(row.get("wholEpsdSumNtslAmt")),
            number(row.get("rnk4WnNope")),
        ])
    draws.sort(key=lambda d: d[0])
    validate(draws)
    return draws


def validate(draws):
    for i, (rnd, date, nums, bonus, *_rest) in enumerate(draws):
        if rnd != draws[0][0] + i:
            raise ValueError(f"{draws[0][0] + i}회가 빠져 있습니다.")
        if len(date) != 10 or len(set(nums)) != 6 or not all(1 <= n <= 45 for n in nums):
            raise ValueError(f"{rnd}회 번호가 올바르지 않습니다: {nums}")
        if bonus in nums or not 1 <= bonus <= 45:
            raise ValueError(f"{rnd}회 보너스 번호가 올바르지 않습니다.")
    if draws[0][0] != 1:
        raise ValueError("1회부터의 데이터가 아닙니다.")


def fetch():
    request = urllib.request.Request(API_URL, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                      "(KHTML, like Gecko) Chrome/130.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
        "Referer": "https://www.dhlottery.co.kr/lt645/result",
        "X-Requested-With": "XMLHttpRequest",
    })
    with urllib.request.urlopen(request, timeout=60) as response:
        text = response.read().decode("utf-8", errors="replace")
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("JSON이 아닌 응답을 받았습니다 (접속 대기·차단 화면이거나 주소가 바뀌었을 수 있습니다):\n" + text[:300])


def save(draws):
    old = []
    if OUT.exists():
        try:
            old = json.loads(OUT.read_text(encoding="utf-8"))
        except ValueError:
            old = []
    if old and draws[-1][0] < old[-1][0]:
        raise ValueError(f"받은 데이터({draws[-1][0]}회)가 저장된 데이터({old[-1][0]}회)보다 오래되었습니다.")
    body = "[\n" + ",\n".join(json.dumps(d, ensure_ascii=False, separators=(",", ":")) for d in draws) + "\n]\n"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists() and OUT.read_text(encoding="utf-8") == body:
        print(f"변경 없음 ({draws[-1][0]}회까지)")
        return
    OUT.write_text(body, encoding="utf-8")
    print(f"저장했습니다: 1~{draws[-1][0]}회 ({draws[-1][1]})")


def main():
    source = sys.argv[1] if len(sys.argv) > 1 else None  # 시험용: 저장해 둔 응답 파일 경로
    payload = json.loads(Path(source).read_text(encoding="utf-8")) if source else fetch()
    save(parse(payload))


if __name__ == "__main__":
    main()
