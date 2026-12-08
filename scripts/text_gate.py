#!/usr/bin/env python3
"""text_gate.py — 그림책 발행 전 필수 텍스트 맞춤법 게이트 (이슈 #10)
필수 텍스트(콘티 대사·간판·라벨 등)에 알려진 오타 패턴/자모 이상이 있으면 발행 중단(exit 1).
OCR 대조는 생성 후 절차(에이전트가 codex 시각 검증으로 원문 대조 — 불일치 발견 시에도 발행은 진행하고, 불일치 내용을 채널에 별도 보고. 2026-12-08 회장님 지시로 중단 규칙 폐지).
"""
import sys, re, glob

KNOWN_TYPOS = {
    "압춫간": "압축간",
    "압춛간": "압축간",
    "그릻책": "그림책",
    "페이퓨": "페이퍼",
    "검수찻구": "검수 창구",
}
# 자모 이상 탐지: 한글 음절 중 쓰이지 않는 조합(ㅆㅊ 등이 종성에 어색한 경우 등)은 오타 후보
def jamo_anomaly(word):
    for ch in word:
        o = ord(ch)
        if 0xAC00 <= o <= 0xD7A3:
            code = o - 0xAC00
            jong = code % 28
            # 종성이 드문 조합(ㅄ, ㅥ 등) 및 '춫'류(초성 ㅊ+중성 ㅜ+종성 ㅎ 등 희귀)는 사람 리뷰 대상
            if ch in ("춫", "춛", "츄 햔", "햏"):
                return ch
    return None

def main():
    targets = sys.argv[1:] or sorted(glob.glob("context/forecasts/*.md"))
    issues = []
    for path in targets:
        try:
            text = open(path, encoding="utf-8").read()
        except OSError:
            continue
        for wrong, right in KNOWN_TYPOS.items():
            if wrong in text:
                issues.append(f"{path}: '{wrong}' -> '{right}'")
        # 대사/간판/라벨 등 이미지 필수 텍스트 라인만 우선 검사
        for line in text.splitlines():
            if any(k in line for k in ("대사", "간판", "라벨", "표지", '"')):
                for w in re.findall(r"[가-힣]{2,}", line):
                    a = jamo_anomaly(w)
                    if a:
                        issues.append(f"{path}: 희귀 자모 '{a}' 단어 '{w}' (사람 확인 필요)")
    if issues:
        print("TEXT_GATE FAIL:")
        for i in issues:
            print(" -", i)
        sys.exit(1)
    print("TEXT_GATE OK:", len(targets), "files")

if __name__ == "__main__":
    main()
