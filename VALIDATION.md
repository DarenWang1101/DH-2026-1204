# v25 validation

- All four generated QMD documents passed standalone Pandoc HTML conversion with citeproc.
- Japanese manual paper citations and generated author-date citation separators checked in HTML; the explicit paper link reads 王・ホドシチェク 2026. EN retains English style.
- Existing OJS cells compared byte-for-byte against v24; all unchanged.
- Reference JSON unchanged from v24. Navigation implementation unchanged.
- Same nominal bunsetsu spelling illustration: けんきゅうはっぴょう, 研究はっぴょう, 研究発表. Mixed form has 2 kanji and 5 hiragana, normalized entropy 0.544568. E quadrants use hypothetical expectations.
- Structural/lexical examples are explanatory: exact implemented P1 columns not specified in supplied digest.
- Native Quarto rendering, Reveal.js fitting and animation not tested (Quarto unavailable).
