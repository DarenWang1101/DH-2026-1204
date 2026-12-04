#!/usr/bin/env python3
"""Regenerate the four native Quarto documents from the shared source fragments."""
from pathlib import Path
import json, re
root=Path(__file__).resolve().parent
source=root/'_source'
captions=json.loads((source/'captions.json').read_text())
plots={
 'history':'atlas.history(filtered,opt,historyBy,timeBin)',
 'features':'atlas.featurePlot(opt)',
 'radial':'atlas.radial(filtered.filter(r=>bandFilter.includes(r.relevance_band)&&(!featureExamples[featureFocus]||featureExamples[featureFocus].includes(r.publication_id))),opt,sectorKey,projection)',
 'evidence':'atlas.evidence(filtered.filter(r=>validationScope==="All related studies"||r.relevance_band==="Core"),opt)',
}
for name in ('index','index-ja','slides','slides-ja'):
    lang='ja' if name.endswith('-ja') else 'en'
    kind='slides' if name.startswith('slides') else 'article'
    text=(source/(name+'.qmd.in')).read_text()
    for f in ('_atlas','_controls','_history','_radial','_matrix'):
        text=text.replace('@@'+f.upper()+'@@',(source/(f+'.qmd')).read_text().strip())
    for key, expression in plots.items():
        caption=captions[kind][lang][key]
        figure_class='.atlas-figure-block .takeaway-figure' if kind=='slides' else '.atlas-figure-block'
        # Same cross-reference div pattern as the original JoVI Gatherplot article.
        figure='::: {#fig-'+key+' '+figure_class+'}\n\n```{ojs}\n//| echo: false\n'+expression+'\n```\n\n'+caption+'\n\n:::'
        if kind=='slides':
            figure+='\n\n::: {.notes}\n'+json.loads((source/'slide-notes.json').read_text())[lang][key]+'\n:::'
        text=text.replace('@@FIG_'+key.upper()+'@@',figure)
    assert not re.search(r'@@[A-Z_]+@@',text), name
    path=root/(name+'.qmd')
    if not path.exists() or path.read_text()!=text: path.write_text(text)
    print('Generated',path.name)
