#!/usr/bin/env python3
"""브라우저 인쇄(PDF) 결과를 '진짜 A4 한 장' PDF로 바꿔 줍니다.

브라우저 인쇄는 인쇄 설정의 기본 용지(US Letter, 215.9×279.4mm)로 출력하면서
인쇄용 지면(210×297mm)을 그 안에 맞춰 축소합니다. 이 스크립트는 그 축소 배율과
가운데 정렬 위치를 계산해, 지면이 A4(210×297mm)에 꼭 맞게 들어간 PDF를 다시 만듭니다.
(글자는 그림으로 바꾸지 않고 그대로 옮깁니다.)

사용법:
  python3 tools/a4_pdf.py <입력.pdf> <출력.pdf>
"""
import sys
import pymupdf

MM = 72.0 / 25.4          # 1mm = 2.8346pt
A4 = (210.0 * MM, 297.0 * MM)
SHEET = (210.0, 297.0)    # 인쇄용 지면 크기(mm)


def convert(src_path, dst_path):
    src = pymupdf.open(src_path)
    if src.page_count != 1:
        raise SystemExit(f"인쇄용 지면이 {src.page_count}장으로 나왔습니다. A4 한 장으로 맞춰야 합니다.")

    page = src[0]
    pw, ph = page.rect.width, page.rect.height
    pw_mm, ph_mm = pw / MM, ph / MM

    # 브라우저가 지면을 용지에 맞춰 줄인 배율과 가운데 정렬 위치
    s = min(pw_mm / SHEET[0], ph_mm / SHEET[1])
    off_x = (pw_mm - SHEET[0] * s) / 2.0
    off_y = (ph_mm - SHEET[1] * s) / 2.0

    out = pymupdf.open()
    out_page = out.new_page(width=A4[0], height=A4[1])
    # 원본 페이지 전체가 놓여야 하는 위치(지면이 A4의 0,0에 오도록 역산)
    target = pymupdf.Rect(-off_x / s * MM, -off_y / s * MM,
                          (-off_x / s + pw_mm / s) * MM, (-off_y / s + ph_mm / s) * MM)
    out_page.show_pdf_page(target, src, 0)

    meta = src.metadata or {}
    out.set_metadata({
        "title": meta.get("title", "윤재 어린이 일간신문"),
        "creator": "윤재 어린이 일간신문 (newspaper/print.html)",
        "producer": "Pickle",
    })
    out.save(dst_path, deflate=True, garbage=4)
    print(f"{dst_path}: {out_page.rect.width/MM:.1f}×{out_page.rect.height/MM:.1f}mm, {out.page_count}장 (축소율 {s:.4f}, 여백 {off_x:.2f}/{off_y:.2f}mm)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    convert(sys.argv[1], sys.argv[2])
