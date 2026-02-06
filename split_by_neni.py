import re
import json

in_path = "kodi_civil_raw.txt"
out_path = "nenet.json"

with open(in_path, "r", encoding="utf-8") as f:
    text = f.read()

pattern = re.compile(r"\bNeni\s+(\d+)\b", re.IGNORECASE)

matches = list(pattern.finditer(text))

nenet = []
for idx, m in enumerate(matches):
    neni_nr = int(m.group(1))
    start = m.start()
    end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
    neni_text = text[start:end].strip()

    nenet.append({
        "neni": neni_nr,
        "text": neni_text
    })

with open(out_path, "w", encoding="utf-8") as f:
    json.dump(nenet, f, ensure_ascii=False, indent=2)

print("U ruajt:", out_path)
print("Nr. neneve:", len(nenet))
print("Shembull (neni i pare):\n")
print(nenet[0]["text"][:800])
