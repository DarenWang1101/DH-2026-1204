# Reference Atlas v27

## Preview all four interconnected documents

Run `bash preview.sh` from this directory. It regenerates the QMD files, renders the entire project, checks the four HTML outputs, and starts project-level preview. Open `/slides-ja.html` from the preview URL for the Japanese presentation. Do not preview a single QMD when testing the switches.

Alternatively: `python3 build.py && quarto render && quarto preview . --no-navigate`.

If using a static server, after rendering run `python3 -m http.server 3425 --directory _output` and open `http://localhost:3425/slides-ja.html`. Static serving does not live-reload.

The global menu retains palette preference and attempts to preserve the current Reveal horizontal/vertical slide index when changing language. Article/deck switches open the counterpart at its beginning.

The conceptual staircase is a qualitative diagram; its axes are independent analytical questions, not quantitative publication measurements. Other introductory slides and the OJS data/plots are retained.

## v14 — report narrative and citations
The two reports contain expanded explanatory prose; slide captions remain concise. Native Pandoc/Quarto author–year citations use `references.bib` and a visible reference section. Feature marks expose source, grouping and a verified name where available. Four common feature identities (eight displayed marks across English and Chinese) were verified from Liu et al. (2025), §6.5. Remaining feature identities are intentionally anonymous, pending the complete inventories. Navigation is unchanged from v13.

## v15 — independent report and unified research program
The article introduction is rewritten as continuous academic prose, with an explicit research objective, four research questions, a conceptual diagram and an explanation of the three analytical dimensions. Both articles retain the detailed literature analysis and a merged research-gap/dissertation-program section. Both decks retain the existing introductory diagrams and animated figures; a single new animated slide connects the three research gaps to the corresponding studies and integrated model. Author and date metadata are Daren Wang and 2026-12-04 (editable in `_source/*.qmd.in`). The bundled `atlas-author-date.csl` adapts Pandoc's Chicago author-date style (CC BY-SA 3.0) to avoid localized year suffixes, and citation links use blue styling. Navigation and all OJS cells are unchanged from v14.

## v17
Restores the v15 integrated research-gap/program section unchanged, then adds three project introductions (NLP2026 Q8-9, Kanji-Kana-Surp, SPR design). Explicit Japanese CSL terms and full citation link styling address locale and year-only link problems. Run `bash preview.sh` as before.

## v18 research-task expansion

Task 1 now introduces both published experiments and an approximate redraw of five bars from Fig. 1 (FPT panel) of Wang & Hodošček (2026), visually rounded to one decimal, without confidence intervals. Consult the linked original paper for the full published figures and results. Task 2 now includes exact illustrative character-count ratios and a theoretical surprisal curve; neither is a measured demo result. The live Hugging Face Space could not be inspected. New figures are in `task-plots/`; the existing atlas dataset remains 123 records (the paper citation is supplementary BibTeX metadata). All existing OJS cells, the research-gap framework and task 3 are unchanged.

## v19
Japanese label and paper citation corrections; token-to-sentence hierarchy; OrthoBalance v0.20 pilot, SPT and SELF plots. See VALIDATION.md.

## v20
Research motivations and linked radial filters; selective source re-audit with unresolved-review.csv; token-to-sentence moved into demo section in articles; OrthoBalance task 2 heading; author 王　簫影. Use bash preview.sh.

## v21
Fixed-position progressive takeaways, shared scope colors, controls on first literature figure, H–E conceptual quadrant, and refreshed classification audit. Explicit uncertainty categories are retained rather than guessed. See VALIDATION.md. Use `bash preview.sh` for all four outputs.

## v22 — consistent takeaways
All 23 content slides in each language now have a 💡 takeaway. Slide-only CSS sets a 42px top-padding gap at the native 1600 × 1000 canvas, retaining invisible fragment space. Expanded conclusions connect the research motivations, literature comparisons and task results. The reference slide and title slide do not need takeaway text. Interactive figures use their expanded captions as the takeaway; static figures retain their source captions. Articles and all OJS cells are unchanged.

## v23 changes
Monochrome cumulative opening slides, paired orthography contrast on slide 5, task motivation blocks, consistent OrthoBalance plot slide with four hypothetical reference examples, and conclusion/limitations in both article and slide formats.

## v24 — research-context transitions

Slide 9 maps the three research dimensions to the literature-review variables. Before each research task, an overview highlights the relevant motivation block(s); matching `data-id` and native Reveal.js `auto-animate` attributes connect the overview to the expanded task frame. The original explanatory text is retained inside the expanded frame with the experimental design, concepts and results. Task 3 remains a proposed experiment. The orthographic examples are bunsetsu-level, and the H/E examples remain hypothetical reference-distribution illustrations.

## v25

Refined wording, Japanese author-date punctuation, Task 1 title, OrthoBalance same-bunsetsu examples and H–E plot, predictor definitions, ablation explanation and research summary. Includes separate Japanese CSL. Run `bash preview.sh` to preview all documents.


## v26 — language revision and speaker scripts

Revised English/Japanese articles and slide wording based on mentor feedback. Each explicit slide has native Reveal.js `.notes`, with separate title-slide narration. Standalone scripts: `speaker-script-en.md` and `speaker-script-ja.md`. See `LANGUAGE-REVIEW.md` and `VALIDATION.md`.

Run `python3 build.py` then `quarto render`, or use `bash preview.sh`. Open either presentation in a browser and press `S` for Speaker View; allow the popup. The public website uses ordinary hosted assets for the presentations (`embed-resources: false`). Speaker notes are included in the delivered HTML; they are not private if the site is public.

For the existing GitHub Pages repository, inspect the diff, commit the revised files, push to main, and run `quarto publish gh-pages`. The package preserves the website configuration.

## v27 — tokenizer terminology, notation, speaker scripts
Distinguish LM tokenization from morphological analysis; typeset H and E as inline mathematics; give all introductory timeline layers the same dark gray, preserving cumulative reveals. Expand the bilingual speaker notes for all 29 explicit slides and title-slide notes, with synchronized standalone scripts. Website configuration remains unchanged.
