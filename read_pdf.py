from pypdf import PdfReader

pdf_path = "Kodi_Civil.pdf"

reader = PdfReader(pdf_path)

print(f"Numri i faqeve: {len(reader.pages)}")
print("\n--- TEKST NGA FAQJA E PARE ---\n")
print(reader.pages[0].extract_text())
