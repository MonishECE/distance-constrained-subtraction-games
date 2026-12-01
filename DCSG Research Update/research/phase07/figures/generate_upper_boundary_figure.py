#!/usr/bin/env python3
"""Visualize exact finite B_(p+A/2) sets at known boundaries."""
from pathlib import Path
import matplotlib.pyplot as plt

pairs = [
    (7,85,171),
    (9,341,683),
    (11,1365,2731),
    (13,5461,10923),
    (15,21845,43691),
    (17,87381,174763),
]
fig,ax=plt.subplots(figsize=(9,7.5))
labels=[]
for i,(j,b,h) in enumerate(pairs):
    y=2*i
    ax.scatter([b/h,1],[y,y],s=105,marker='o',label='At K' if i==0 else None)
    ax.scatter([1],[y+0.65],s=105,marker='x',label='At K+1' if i==0 else None)
    labels.extend([(y,f'j={j}, k=K'),(y+0.65,f'j={j}, k=K+1')])
ax.set_yticks([p[0] for p in labels],labels=[p[1] for p in labels])
ax.set_xlim(0.34,1.12)
ax.invert_yaxis()
ax.set_xlabel('P-reaching removal, divided by h = A/2')
ax.set_title('Upper-boundary change: blocker disappears (six checked groups)')
ax.grid(axis='x',alpha=0.3)
ax.legend(loc='lower left')
fig.text(0.5,0.02,'Exact finite computations only. A uniform parameter proof remains open.',ha='center',fontsize=9)
fig.tight_layout(rect=[0,0.05,1,1])
output=Path(__file__).with_name('fig_08_upper_boundary_transition.png')
fig.savefig(output,dpi=170)
print(output)
