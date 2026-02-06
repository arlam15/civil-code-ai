from pypdf import PdfReader

pdf_path = "Kodi_Civil.pdf"
out_path = "kodi_civil_raw.txt"

reader = PdfReader(pdf_path)

all_text = []
for i, page in enumerate(reader.pages):
    text = page.extract_text() or ""
    all_text.append(f"\n\n--- PAGE {i+1} ---\n\n")
    all_text.append(text)

full_text = "".join(all_text)

with open(out_path, "w", encoding="utf-8") as f:
    f.write(full_text)

print("U ruajt:", out_path)
print("Gjatesia (karaktere):", len(full_text))
