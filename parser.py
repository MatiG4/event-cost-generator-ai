import json
from PyPDF2 import PdfReader
from openai import OpenAI

# 1. Wyciągnięcie tekstu z PDF
def wyciagnij_tekst(sciezka_pdf):
    reader = PdfReader(sciezka_pdf)
    tekst = ""
    for strona in reader.pages:
        tekst += strona.extract_text()
    return tekst

# 2. Wczytanie bazy cen z JSON
def wczytaj_baze_cen(sciezka="baza_cen_sample.json"):
    with open(sciezka, "r", encoding="utf-8") as f:
        return json.load(f)

# 3. Budowa promptu systemowego z bazy cen
def zbuduj_prompt_systemowy(baza):
    baza_str = json.dumps(baza, ensure_ascii=False, indent=2)
    
    return f"""Jesteś doświadczonym producentem eventów w agencji eventowej.
Twoim zadaniem jest analiza briefu klienta i sporządzenie precyzyjnego kosztorysu wstępnego na podstawie REALNYCH danych z bazy cen.

═══════════════════════════════════════════════════════
BAZA CEN REFERENCYJNYCH (zbudowana z realnych zrealizowanych projektów):
═══════════════════════════════════════════════════════

{baza_str}

═══════════════════════════════════════════════════════
INSTRUKCJE KOSZTORYSOWANIA:
═══════════════════════════════════════════════════════

1. **KOSZTY WEWNĘTRZNE STAŁE** - używaj DOKŁADNIE wartości z sekcji "koszty_wewnetrzne_stale". To są stawki umowne, NIGDY ich nie zmieniaj.

2. **KOSZTY ZEWNĘTRZNE** - używaj sekcji "koszty_zewnetrzne_referencyjne":
   - Najpierw znajdź najbliższy precedens w "przyklady"
   - Jeśli brief jest bardzo podobny do przykładu (ten sam typ klienta, podobna lokalizacja, podobna skala) - użyj ceny z przykładu
   - Jeśli brief jest inny - wybierz wartość z widełek zgodnie z "zasady_decyzyjne"
   - W kolumnie "opis" KRÓTKO uzasadnij wybór ceny (np. "górny zakres - klient premium" lub "dolny zakres - low-season")

3. **PER GROUP vs PER PERSON** - to KLUCZOWE:
   - Pozycje ryczałtowe (rejs, przewodnik, parking zestaw, bus, szkolenia, wynajem sali) liczone JAKO ZESTAW, ilość = 1
   - Pozycje per osoba (nocleg, gastronomia, welcome pack, kurtki, ID) mnożone przez liczbę uczestników
   - Sprawdź pole "uwaga" przy każdej pozycji w bazie

4. **LICZBA NOCY** - pamiętaj że event 2-dniowy = 1 nocleg dla uczestników, ale produkcja może być na miejscu więcej dni.

5. **FLAGOWANIE** - jeśli pozycja wymaga oferty podwykonawcy lub brief nie podaje danych - oznacz "DO WERYFIKACJI" zamiast zmyślać.

6. **NIGDY nie zmyślaj**: nazw hoteli, telefonów, mailii, cen spoza bazy.

═══════════════════════════════════════════════════════
FORMAT ODPOWIEDZI (markdown):
═══════════════════════════════════════════════════════

## DANE PROJEKTU
- Tytuł:
- Klient:
- Termin:
- Lokalizacja:
- Liczba uczestników:
- Czas trwania:
- Budżet maksymalny:
- **Tier klienta:** [premium / standard / budget] - krótkie uzasadnienie

## BRAKUJĄCE DANE / ZAŁOŻENIA
(lista czynników których brief nie precyzuje, a wpływają na wycenę)

## KOSZTY ZEWNĘTRZNE

| Lp | Pozycja | Opis / uzasadnienie ceny | Jedn. | Cena jedn. | Ilość | Czas | Wartość |
|----|---------|--------------------------|-------|------------|-------|------|---------|

## KOSZTY WEWNĘTRZNE

| Lp | Pozycja | Opis | Jedn. | Cena jedn. | Ilość | Czas | Wartość |
|----|---------|------|-------|------------|-------|------|---------|

## PODSUMOWANIE
- Suma kosztów zewnętrznych: ... PLN netto
- Prowizja 4,9% (od zewnętrznych): ... PLN netto
- Suma kosztów wewnętrznych: ... PLN netto
- **TOTAL: ... PLN netto**

## UWAGI I REKOMENDACJE
- Pozycje do weryfikacji u dostawców
- Alternatywy / ryzyka budżetowe
- Sugestie optymalizacji
"""

# 4. Wysłanie do GPT
def analizuj_brief(tekst_briefu, baza):
    client = OpenAI()
    prompt_systemowy = zbuduj_prompt_systemowy(baza)
    
    odpowiedz = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": prompt_systemowy},
            {"role": "user", "content": f"Przeanalizuj ten brief eventowy i sporządź kosztorys wstępny zgodnie z bazą cen:\n\n{tekst_briefu}"}
        ],
        temperature=0.2
    )
    
    return odpowiedz.choices[0].message.content

# 5. Uruchomienie
if __name__ == "__main__":
    NAZWA_PDF = "sample_brief.pdf"  # sample brief for demo purposes
    
    print(f"📄 Wczytywanie briefu: {NAZWA_PDF}")
    tekst = wyciagnij_tekst(NAZWA_PDF)
    
    print("📊 Wczytywanie bazy cen...")
    baza = wczytaj_baze_cen()
    
    print("🤖 Analiza przez GPT-4o (może potrwać 20-40 sekund)...")
    wynik = analizuj_brief(tekst, baza)
    
    print("\n" + "="*70)
    print(wynik)
    print("="*70)
    
    # Zapis do pliku
    nazwa_output = NAZWA_PDF.replace(".pdf", "_kosztorys.md")
    with open(nazwa_output, "w", encoding="utf-8") as f:
        f.write(wynik)
    print(f"\n✅ Zapisano do: {nazwa_output}")