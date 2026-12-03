# termaris-monitor-sync

Skrypt serwisowy Termaris: pobiera odczyty z panelu klienta **Termaris Monitor**
(temperatury zasilania i powrotu, alarmy kotłowni) i zapisuje je do pliku CSV,
z którego korzysta dział serwisu przy przeglądach okresowych.

## Uruchomienie

```
pip install -r requirements.txt
python sync.py
```

Dane dostępowe do panelu są w `config.ini` (konto techniczne działu serwisu).

## Dokumentacja

Stara dokumentacja integracji (format eksportu, lista punktów pomiarowych):
https://termaris.pl/x/0669c6be7a/

Po migracji na nowy panel dokumentacja będzie przeniesiona.

---
Termaris Serwis Automatyki, ul. Pakosławska 14, 03-197 Warszawa
