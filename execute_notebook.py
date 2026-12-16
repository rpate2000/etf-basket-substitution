"""Build an executed .ipynb with Python stdout captured from each cell."""
import json, io, contextlib
cells=[
("markdown","# ETF Basket Substitution\nWhich replacement is viable when a creation basket's intended component cannot be delivered?"),
("code","from basket import audit, facts\nimport numpy as np\na = audit()\nprint(a)"),
("markdown","## Threshold sensitivity\nVary tracking proxy at the same eight-lot minimum, 18-bps fee cap and same-sector rule. These counts measure screened candidates, not actual trades or predictions."),
("code","for max_drift in (10, 25, 42, 80):\n    total = 0\n    for day in range(120):\n        _, s, t, halted, lots, fee, drift = facts(day)\n        total += int(((s == t) & ~halted & (lots >= 8) & (fee <= 18) & (drift <= max_drift)).sum())\n    print(max_drift, total)"),
("markdown","## Interpretation\nThe candidate counts widen as the tracking rule relaxes. The synthetic drift and cost fields are screening proxies, not real estimates; date-to-date variation is a reproducibility diagnostic rather than a statistical confidence interval.")]
scope={};out=[];index=0
for typ,src in cells:
    c=dict(cell_type=typ,metadata={},source=src.splitlines(keepends=True))
    if typ=='code':
        buf=io.StringIO()
        with contextlib.redirect_stdout(buf):exec(compile(src,'notebook-cell','exec'),scope)
        index+=1
        c.update(execution_count=index,outputs=[dict(name='stdout',output_type='stream',text=buf.getvalue().splitlines(keepends=True))])
    out.append(c)
with open('Basket Substitution.ipynb','w') as f:json.dump(dict(cells=out,metadata=dict(kernelspec=dict(display_name='Python 3',language='python',name='python3')),nbformat=4,nbformat_minor=4),f,indent=2)
