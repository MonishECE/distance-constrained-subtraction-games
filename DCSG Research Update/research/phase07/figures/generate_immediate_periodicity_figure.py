#!/usr/bin/env python3
"""Create a figure from exact certificate classification, not conjectural data."""
from __future__ import annotations
import json
from pathlib import Path
import matplotlib.pyplot as plt
ROOT=Path(__file__).resolve().parents[1]
report=json.loads((ROOT/'artifacts/phase6/immediate_periodicity.json').read_text())
items=[r for r in report['regimes'] if r['j']>=5]
fig,ax=plt.subplots(figsize=(10,5.8))
labels=[f"j={r['j']}, A={r['A']}" for r in items]
nonzero=[r['nonzero_witness_offset'] for r in items]
pure=[r['pure_from_heap_zero'] for r in items]
y=range(len(items))
ax.barh(list(y),nonzero,label='Later window start (7 per interval)')
ax.barh(list(y),pure,left=nonzero,label='Full rows periodic from heap zero')
ax.set_yticks(list(y),labels)
ax.set_xlabel('Number of certified parameter values')
ax.set_title('Two forms of periodicity inside the ten certified intervals')
ax.invert_yaxis()
ax.legend(loc='lower right',fontsize=9)
ax.grid(axis='x',alpha=0.25)
for i,(a,b) in enumerate(zip(nonzero,pure)):
    ax.text(a+b+20,i,f'{a+b:,}',va='center',fontsize=8)
ax.set_xlim(0,max(a+b for a,b in zip(nonzero,pure))*1.13)
fig.tight_layout()
dest=ROOT/'figures/fig_09_immediate_periodicity.png'
fig.savefig(dest,dpi=160,bbox_inches='tight')
plt.close(fig)
print('Generated',dest)
