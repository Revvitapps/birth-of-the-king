# 25 Days of Jesus (free Advent cards)

Free lead magnet for Beyond the Manger. Rebuilt 2026-11-30 from the flattened-image PDF into real text in the curriculum's brand (navy #1f2f5c, gold #c9a24a, cream, Inter + Caladea, cover painting).

Build: `ART=art python3 build.py <this folder> advent.html && node render.js $PWD/advent.html out.pdf` (COVER_VERSION=1, 2 or 3 picks the advent calendar cover; advent_calendar.py alone renders all three; pass c123 as the third argument for a card-size comparison sheet)

Pages: 1 advent calendar cover (25 Beyond the Manger paintings), 2 print instructions, 3-10 two-sided sheets (backs mirrored left-right for **flip on short edge**), 11-18 one-sided cut-fold-glue version, 19 Beyond the Manger page.

Rules: never the word "Christmas"; footer "© 2026 Beyond the Manger"; owner Athena Bryan. The store line (`STORE` in build.py) says to search Etsy until a direct link is set.
fonts/: Inter (SIL OFL) converted to TrueType so Chromium does not embed Type 3 fonts.
