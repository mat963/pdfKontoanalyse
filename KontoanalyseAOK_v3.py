import pdfplumber
import re

def finde_aok_zeilen_2022(pdf_path):
    aok_zeilen_2022 = []
    gesamtbetrag_2022 = 0.0

    # Regex für Datum und Betrag
    datum_regex = re.compile(r'\b(?:\d{1,2}\.\d{1,2}\.2022|\d{4}-\d{2}-\d{2})\b')
    betrag_regex = re.compile(r'-(\d{1,3}(?:\.\d{3})*,\d{2})')  # z. B. 1.234,56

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

                    # Prüfe auf Datum 2022
                    if any(datum_regex.search(k) for k in kontext):
                        # Suche nach Betrag
                        betraege = betrag_regex.findall(kontext_text)
                        for betrag in betraege:
                            # Umwandlung von z. B. "1.234,56" zu float
                            betrag_clean = betrag.replace('.', '').replace(',', '.')
                            try:
                                gesamtbetrag_2022 += float(betrag_clean)
                            except ValueError:
                                pass

                        aok_zeilen_2022.append(kontext_text)

    return aok_zeilen_2022, gesamtbetrag_2022

# Beispielnutzung
pdf_datei = "pdf24_zusammengefügt.pdf"
ergebnisse, summe = finde_aok_zeilen_2022(pdf_datei)

for idx, eintrag in enumerate(ergebnisse, 1):
    print(f"\n📄 Treffer {idx}:\n{eintrag}")

print(f"\n💰 Gesamtbetrag der AOK-Zahlungen aus 2022: {summe:,.2f} €")
