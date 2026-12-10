# Własna instalacja

Demo uruchom według [szybkiego startu](../README.md#szybki-start). Do własnych danych przygotuj oddzielny, pusty katalog:

```bash
python tools/init_local.py --data-dir .runtime/local
python tools/set_admin_password.py --help
python app.py --profile local --data-dir .runtime/local
```

Inicjalizator tworzy pusty katalog lokalizacji i pusty schemat słowników. Nie pobiera urzędowego rejestru. Przed dodaniem rzeczywistych lokalizacji należy przygotować `data/teryt.db` z tabelami `simc(sym,nazwa,woj,pow,gmi)` i `ulic(sym_ul,sym,cecha,nazwa_1,nazwa_2)` oraz udokumentować źródło danych. Nie zastępuj kodów urzędowych kodami demonstracyjnymi.

Ustaw `PGE_ADMIN_PASSWORD_FILE` na ścieżkę do pliku ze skrótem hasła, a `PGE_PUBLIC_ORIGIN` na dokładny adres HTTPS. Aby utworzyć plik ze skrótem, uruchom interaktywne narzędzie i postępuj zgodnie z jego instrukcją. Zapisz plik poza repozytorium i ogranicz dostęp do niego. Na potrzeby lokalnego HTTP na adresie pętli zwrotnej możesz ustawić `PGE_ADMIN_LOCAL_HTTP=1`. Na publicznym serwerze użyj HTTPS.

Po zalogowaniu otwórz panel polityki publikacji pod `/api/admin/publication/setup`. Nowe lokalizacje są prywatne. Zatwierdź osobno źródła i konkretne wartości pól. Dane bez wymaganych decyzji pozostają prywatne. Decyzja w panelu nie nadaje praw do danych.

Profil `local` nie uruchamia harmonogramu skanowania. Profil `live` wymaga zmiany profilu konfiguracji, rzeczywistych lokalizacji i słowników, jawnej listy `enabled_sources` oraz decyzji zezwalających na pobieranie i przechowywanie danych. Sprawdź warunki źródeł przed ich aktywacją. Domyślnie wysyłka pozostaje wyłączona. Ta część wersji alpha wymaga własnego odbioru na docelowych danych.

## Serwer

Skorzystaj z [jednostki systemd](../deploy/community/monitor-osd-community.service). Wzór uruchamia usługę na porcie 8082 jako odrębny użytkownik, z własnym katalogiem danych i środowiskiem Pythona. Przed startem utwórz konto usługi, środowisko i demo w docelowym katalogu; nadaj mu prawo zapisu wyłącznie do jego danych. Z konta usługi sprawdź dostęp do interpretera i odczyt plików wydania, w tym pulpitu SNUT i definicji scenariusza. Po rozpakowaniu upewnij się, że konto może przechodzić przez wszystkie katalogi wydania. Katalog kodu powinien pozostać tylko do odczytu.

Domena demo musi wskazywać tę usługę. Ustaw publiczny adres w osobnym pliku środowiska; nie dodawaj haseł ani tokenów do Git. Monitoring gotowości powinien wymagać odpowiedzi JSON z polem `"status": "ready"` pod `/health/ready`.

## Kopie i aktualizacje

Własną instalację kopiuj spójnie po zatrzymaniu usługi albo przez chronione API migawek. `service_backup.py` definiuje dozwolone pliki Community. Kopia obejmuje także politykę publikacji. Odtwarzaj wyłącznie do nowego katalogu i sprawdź działanie przed przełączeniem.

Wydanie instaluj w nowym katalogu `releases/<wersja>`, sprawdź sumy SHA-256 i przełącz `current` po odbiorze. Przed migracją schematu zachowaj kopię. Powrót do starego kodu wymaga zgodnego schematu lub odtworzenia kopii. Nie uruchamiaj starej wersji na niezgodnej bazie.
