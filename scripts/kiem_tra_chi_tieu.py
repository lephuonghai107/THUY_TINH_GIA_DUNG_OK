#!/usr/bin/env python3
"""Kiểm tra data/chi-tieu-v7.csv: đủ cột, khóa không trùng, cờ không chắc."""
import csv
import pathlib
import sys
from collections import Counter

CSV = pathlib.Path(__file__).resolve().parent.parent / "data" / "chi-tieu-v7.csv"
COLS = ["trang_v7", "pham_vi", "chi_tieu", "gia_tri_nhu_in", "don_vi", "ky",
        "ghi_chu_pham_vi", "nguon_ghi_tren_trang", "do_tin_cay"]


def main() -> int:
    rows = list(csv.DictReader(CSV.open(encoding="utf-8")))
    assert rows, "CSV rỗng"
    assert list(rows[0].keys()) == COLS, f"cột lệch: {list(rows[0].keys())}"
    keys = Counter((r["trang_v7"], r["pham_vi"], r["chi_tieu"], r["ky"], r["don_vi"]) for r in rows)
    dup = [k for k, v in keys.items() if v > 1]
    unsure = [r for r in rows if r["do_tin_cay"] == "khong-chac"]
    empty = [r for r in rows if not r["gia_tri_nhu_in"].strip()]
    print(f"{len(rows)} dòng; {len(unsure)} dòng [không chắc]; "
          f"{len(dup)} khóa trùng; {len(empty)} dòng thiếu giá trị")
    for k in dup[:10]:
        print("TRÙNG:", k)
    return 1 if empty else 0


if __name__ == "__main__":
    sys.exit(main())
