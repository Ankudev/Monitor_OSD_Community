# Zasady projektu

Pisz po polsku zgodnie z [zasadami redakcji projektu](docs/zasady-jezyka-polskiego.md). Stosuj je w interfejsie, dokumentacji, opisach API, komunikatach diagnostycznych, komentarzach i opisach zmian. Prace właściciela opisuj w pierwszej osobie liczby pojedynczej w czasie przeszłym. W poleceniach i komunikatach używaj formy właściwej dla ich celu.

Przy redakcji sprawdź tekst z implementacją. Zachowuj polecenia, identyfikatory, kontrakty API, autorstwo i oryginalną treść danych zewnętrznych. Edytuj README.md i odtwórz web/readme.html poleceniem python tools/render_readme.py. Odróżniaj komunikat operatora, dopasowanie i potwierdzenie objęcia punktu od pomiaru zasilania.

Pracuj wyłącznie na danych syntetycznych w testach. Nie dodawaj danych prywatnych, baz roboczych, sekretów ani historii innego repozytorium. `.runtime`, `.local-evidence` i dokumenty planowania nie są publikowane.

Demo ma pozostawać tylko do odczytu i bez połączeń części serwerowej z operatorami, geokodera i dostawców powiadomień. Zachowuj oznaczenia symulacji również w API, historii i eksportach. Nie obchodź polityki publikacji.

Zmiany SNUT wprowadzaj w wersjonowanych plikach Homera, nie w gotowym pakiecie. Przed wydaniem sprawdź testy, paczkę i świeżą instalację. Wyniki lokalne, CI i wdrożenia raportuj osobno.
