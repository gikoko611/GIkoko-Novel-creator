#!/usr/bin/env python3
from pathlib import Path
import re, sys

root = Path("novels/the-last-cosmos-of-the-gods")
sources = [root / "MANUSCRIPT.md"] + sorted(root.glob("CHAPTERS_*.md"))
digit_map = str.maketrans("၀၁၂၃၄၅၆၇၈၉", "0123456789")
# Match individual chapter headings only; range headings such as "အခန်း ၃၆၁–၃၆၅" are excluded.
pattern = re.compile(r"^#{1,5}\s*အခန်း\s*\(?\s*([0-9၀-၉]+)\s*\)?\s+[—–-]\s+.+$", re.M)
chapters = {}
duplicates = []
for path in sources:
    text = path.read_text(encoding="utf-8")
    matches = list(pattern.finditer(text))
    for i, match in enumerate(matches):
        number = int(match.group(1).translate(digit_map))
        end = matches[i+1].start() if i+1 < len(matches) else len(text)
        block = text[match.start():end].strip()
        if number in chapters:
            duplicates.append((number, str(path)))
        else:
            chapters[number] = block

missing = sorted(set(range(1, 501)) - set(chapters))
extra = sorted(n for n in chapters if n < 1 or n > 500)
if missing or duplicates or extra:
    print("VALIDATION FAILED")
    print("Missing chapters:", missing)
    print("Duplicate chapters:", duplicates)
    print("Out-of-range chapters:", extra)
    sys.exit(2)

output = Path("THE_LAST_COSMOS_OF_THE_GODS_500_CHAPTERS.md")
parts = [
    "# နတ်ဘုရားတို့၏ နောက်ဆုံးစကြဝဠာ",
    "## THE LAST COSMOS OF THE GODS",
    "",
    "**အခန်း ၁ မှ ၅၀၀ အထိ — ပြည့်စုံသော စာမူ**",
    "",
    "---",
    ""
]
for n in range(1, 501):
    parts.append(chapters[n])
    parts.append("\n\n---\n")
output.write_text("\n\n".join(parts), encoding="utf-8")
print(f"PASS: {len(chapters)} chapters, 1–500 continuous, no duplicates.")
print("Structural check only: chapter sequence is complete and each chapter occurs exactly once.")
print(f"Created {output} ({output.stat().st_size} bytes).")
