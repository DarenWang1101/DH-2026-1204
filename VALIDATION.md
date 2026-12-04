# v27 validation

- Based on the actual v26 project archive. Four QMD documents regenerated from `_source` using `build.py`.
- Clarified language-model tokenization versus morphological segmentation in English and Japanese task 2 descriptions and speaker notes. Inline math notation for H and E applied throughout the relevant prose, tables, captions and conclusions; existing SVG plots preserved.
- The `.early-scope` CSS rules now assign the same `#222` color to all four node classes regardless of palette; existing fragment markup remains unchanged.
- Each deck has 29 nonempty explicit native notes blocks, and title-slide narration is configured separately via `data-notes`. The two standalone scripts each contain 30 entries. The notes are expanded with slide-specific narration, examples, visual cues and interpretation of the findings.
- Standalone Pandoc conversion with citeproc and MathJax succeeded for all four documents. Each Reveal output contains 29 nonempty `aside.notes` elements. For this compatibility check only, OJS fences were converted to ordinary JavaScript fences in temporary copies. Native QMD files retain their original OJS cells. Existing standalone Pandoc warnings about Quarto figure cross-references and Japanese translations remain.
- All OJS cells, reference datasets, citation styles, visualization assets, custom global navigation and website configuration retained from v26; OJS cells and data/plot files compared byte-for-byte.
- Native Quarto is unavailable in this environment. Actual layout, MathJax rendering in the separate Speaker View window, generated title-slide note, cumulative animation playback and GitHub Pages deployment require local verification. No live repository changes were made.
