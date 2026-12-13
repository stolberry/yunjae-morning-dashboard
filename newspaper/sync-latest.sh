#!/bin/sh
# 사용법: ./sync-latest.sh 2026-12-14
# data/YYYY-MM-DD.json 을 data/latest.json 으로 복사합니다.
set -e
D="$1"
if [ -z "$D" ]; then echo "사용법: ./sync-latest.sh YYYY-MM-DD"; exit 1; fi
F="data/$D.json"
if [ ! -f "$F" ]; then echo "$F 파일이 없어요."; exit 1; fi
python3 -c "import json,sys; json.load(open('$F',encoding='utf-8'))" || { echo "JSON 형식 오류"; exit 1; }
cp "$F" data/latest.json
echo "data/latest.json <- $F 복사 완료"
