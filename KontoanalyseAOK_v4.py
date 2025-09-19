import pdfplumber
import re

def finde_aok_zeilen_fuer_jahr(pdf_path, jahr, nur_negative=False):
    aok_zeilen = []
    gesamtbetrag = 0.0

    # Regex für Datum wie 01.01.2023 oder 2023-01-01
    datum_regex = re.compile(rf'\b(?:\d{{1,2}}\.\d{{1,2}}\.{jahr}|\d{{4}}-\d{{2}}-\d{{2}})\b')

    # Regex für Betrag (optional mit Minuszeichen)
    if nur_negative:
        betrag_regex = re.compile(r'-(\d{1,3}(?:\.\d{3})*,\d{2})')
    else:
        betrag_regex = re.compile(r'(-?\d{1,3}(?:\.\d{3})*,\d{2})')  # erlaubt auch positive

    with pdfplumber.open(pdf_path) as pdf:
        for seite in pdf.pages:
            text = seite.extract_text()
            if not text:
                continue

            zeilen = text.split('\n')

            for i, zeile in enumerate(zeilen):
                if "AOKNORDWEST" in zeile.upper():
                    kontext = zeilen[max(0, i-2):min(len(zeilen), i+3)]
                    kontext_text = '\n'.join(kontext)

                    if any(datum_regex.search(k) for k in kontext):
                        betraege = betrag_regex.findall(kontext_text)
                        for betrag in betraege:
                            betrag_clean = betrag.replace('.', '').replace(',', '.')
                            try:
                                gesamtbetrag += float(betrag_clean)
                            except ValueError:
                                pass

                        aok_zeilen.append(kontext_text)

    return aok_zeilen, gesamtbetrag

pdf_datei = "pdf24_zusammengefügt.pdf"

for jahr in [2022, 2023, 2024]:
    ergebnisse, summe = finde_aok_zeilen_fuer_jahr(pdf_datei, jahr, nur_negative=True)
    print(f"\n📅 Zahlungen aus {jahr} (nur negativ):")
    for idx, eintrag in enumerate(ergebnisse, 1):
        print(f"\n🔹 Treffer {idx}:\n{eintrag}")
    print(f"\n💰 Gesamtbetrag {jahr}: {summe:,.2f} €")
