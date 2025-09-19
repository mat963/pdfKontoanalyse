import pdfplumber

def finde_aok_zeilen(pdf_path):
    aok_zeilen = []

    with pdfplumber.open(pdf_path) as pdf:
        for seite in pdf.pages:
            text = seite.extract_text()
            if not text:
                continue

            # Zerlege den Text in einzelne Zeilen
            zeilen = text.split('\n')

            # Suche nach Zeilen mit "AOK" und typischen Überweisungsbegriffen
            for i, zeile in enumerate(zeilen):
                if "AOKNORDWEST" in zeile.upper():
                    # Optional: Kontextzeilen davor/danach mitnehmen
                    kontext = zeilen[max(0, i-2):min(len(zeilen), i+3)]
                    aok_zeilen.append('\n'.join(kontext))

    return aok_zeilen

# Beispielnutzung
pdf_datei = "pdf24_zusammengefügt.pdf"
ergebnisse = finde_aok_zeilen(pdf_datei)

for idx, eintrag in enumerate(ergebnisse, 1):
    print(f"\n🔍 Treffer {idx}:\n{eintrag}")
