# sudoku

Android/iPhone-app (PWA) med Sudoku. Fungerar utan uppkoppling.

- Fyra svårighetsgrader: Lätt, Medel, Svår och Expert. Varje spel skapas
  slumpmässigt och har alltid exakt en lösning. Lätt och Medel går att lösa
  med enkla steg, Expert kräver kluriga steg.
- Klocka som pausas automatiskt när man lämnar appen.
- Anteckningar, ångra, sudda och felräknare (fel siffror blir röda).
- Ledtrådar som förklarar varför en siffra ska stå där den står.
- Statistik per svårighetsgrad: spelade, klarade, bästa tid, snittid, svit,
  samt de senast klarade spelen.
- Nio teman (🎨): Följ telefonen, Ljust, Mörkt, Papper, Hav, Rosa, Skog,
  Lavendel och Hög kontrast.
- Pågående spel, tema och statistik sparas i telefonen (localStorage).

Filer:

- `index.html` – appen; svårighetsgraderna (`NIVAER`) ställs in överst i skriptet,
  temafärgerna överst i CSS:en (lägg till nya teman där och i `TEMAN`)
- `scripts/ikoner.py` – ritar ikonerna (`python scripts/ikoner.py`)

På datorn går det också att spela med tangentbordet: piltangenter, 1–9,
Backspace, N (anteckningar), H (ledtråd), Ctrl+Z (ångra), mellanslag (paus).
