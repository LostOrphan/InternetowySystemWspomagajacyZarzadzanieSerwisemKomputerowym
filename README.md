# Internetowy system wspomagający zarządzanie serwisem komputerowym

Prosta aplikacja do pomocy działania serwisów komputerowych

## Wymagania

- Python 3.14.3 lub nowszy
- PostgreSQL 17.9 
- Node.js 24.14.1 lub nowszy


## Konfiguracja Backendu
Z pozycji folderu głównego repozytorium
```powershell
cd backend
py -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
Następnie należy uzupełnić `backend/.env` wszystkimi potrzebnymi informacjami, oraz utworzyć pustą bazę danych w PostgreSQL nazwaną tak samo jak w `DB_NAME`, a następnie wykonać migrację.

```powershell
python manage.py migrate
python manage.py first_run
python manage.py runserver
```

Istniejące komendy Django:
- `python manage.py first_run` - pozwala utworzyć pierwsze konto (Administrator) + opcjonalnie zaimportować miasta z pliku SIMC.CSV (dołączony plik wykorzystywany podczas tworzenia programu pozyskany ze strony [GUS](https://eteryt.stat.gov.pl/eTeryt/rejestr_teryt/udostepnianie_danych/baza_teryt/uzytkownicy_indywidualni/pobieranie/pliki_pelne.aspx)).
```powershell
python manage.py first_run --csv-file C:\path\to\SIMC.csv
```
- `python manage.py import_simc` - import/aktualizacja danych miast z pliku SIMC w formacie csv.
- `python manage.py flushexpiredtokens` - czyści tabelę czarnej listy tokenów JWT. Można wykonywać regularnie.
- `python manage.py cleanup_public_email_verifications` - czyści tabelę kodów weryfikacyjnych. Można wykonywać regularnie.

Dokumentacja API dostępne pod `http://localhost:8000/api/docs/`.

Testy aplikacji można uruchomić komendą `python manage.py test`

## Konfiguracja Frontendu

Z głównego folderu repozytorium

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
```

Następnie należy uzupełnić `frontend/.env` wszystkimi potrzebnymi informacjami.

Serwer deweloperski można uruchomić przy pomocy `npm run dev`