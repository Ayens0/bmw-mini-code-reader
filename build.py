"""Rebuild the standalone offline HTML using Python 3, without dependencies."""
from pathlib import Path
import json
import re

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "bmw": ("bmw.txt", "VCM车辆配置订单FA-VO代码.txt"),
    "mini": ("mini.txt", "BMW_Mini_车辆配置代码.txt"),
}

def build():
    library = {}
    for brand, (filename, source_name) in SOURCES.items():
        rows = []
        for line in (ROOT / filename).read_text(encoding="utf-8-sig").splitlines():
            match = re.match(r"^([A-Z][A-Z0-9]{3}[AZ]|[A-Z0-9]{3})\s+(.+)", line.strip())
            if not match:
                continue
            full_code, description = match.groups()
            code = full_code[1:4] if len(full_code) == 5 else full_code
            rows.append({"c": code, "f": full_code, "d": description})
        library[brand] = {"source": source_name, "rows": rows}
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    if template.count("__DATA__") != 1:
        raise ValueError("Template must contain exactly one __DATA__ placeholder")
    payload = json.dumps(library, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    (ROOT / "index.html").write_text(template.replace("__DATA__", payload), encoding="utf-8")
    for brand, data in library.items():
        print(f"{brand.upper()}: {len(data['rows'])} records")

if __name__ == "__main__":
    build()
