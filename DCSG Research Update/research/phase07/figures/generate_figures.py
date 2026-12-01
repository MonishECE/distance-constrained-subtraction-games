"""Exact, reproducible educational figures for distance-constrained games.
Run: python figures/generate_figures.py
Uses matplotlib/numpy (not required by mathematical verifiers).
Figures are audit aids, not finished ISEF poster content.
"""
from __future__ import annotations
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(OUT.parent/'tests'))
from independent_hierarchy_audit import event_solver, REGIMES

plt.rcParams.update({'font.size':10,'figure.dpi':135,'savefig.dpi':165})

def save(fig,name):
 fig.savefig(OUT/name,bbox_inches='tight',facecolor='white')
 plt.close(fig)

# Figure 1: actual move legality, s=2, k=5, m=1, n=10.
fig,ax=plt.subplots(figsize=(8.8,3.1))
rs=np.arange(1,6)
ok=[abs(int(r)-2)>1 for r in rs]
ax.bar(rs,[1]*5,color=['#2E8B57' if x else '#C96C5B' for x in ok],width=.66)
for r,leg in zip(rs,ok):ax.text(r,.52,'legal' if leg else 'illegal',ha='center',color='white',weight='bold',fontsize=9)
ax.set_xticks(rs);ax.set_xlabel('Candidate removal r');ax.set_ylim(0,1.16);ax.set_yticks([])
ax.set_title('Figure 1 · Legal removals after s=2 (n=10, k=5, m=1)')
ax.text(.5,-.28,'First move: all r = 1,2,3,4,5 are legal (there is no previous s).',transform=ax.transAxes,ha='center',fontsize=9)
save(fig,'fig_01_legal_moves.png')

# Figure 2: exact P/N row heatmap for small k.
k,m,upto=8,1,60
codes,starts=event_solver(k,m,upto)
mat=np.zeros((k,upto+1),dtype=np.int8)
for n,c in enumerate(codes):
 if c==-1: mat[:,n]=1
 elif c>0:
  v=c-2; lo=v//k+1; hi=v%k+1
  mat[lo-1:hi,n]=1
fig,ax=plt.subplots(figsize=(11,3.7))
ax.imshow(mat,cmap=plt.matplotlib.colors.ListedColormap(['#E2ECF2','#226C84']),aspect='auto',origin='lower',interpolation='nearest',extent=[-.5,upto+.5,.5,k+.5])
ax.set_xlabel('Heap size n');ax.set_ylabel('Previous removal s');ax.set_yticks(range(1,k+1));ax.set_title('Figure 2 · Exact losing full-states (dark=P) for k=8, m=1')
ax.text(0,-.28,'Computed from the exact interval recurrence; dark cells mean losing after a previous move.',transform=ax.transAxes,fontsize=9)
save(fig,'fig_02_p_state_grid.png')

# Figure 3: exact starting P positions vs 3 residues for k=58 m=1.
k,A=58,86;p=2*k+A+2; upto=2*p+50
_,starts=event_solver(k,1,upto)
actual=np.array([i for i,n in enumerate(starts) if n])
fig,ax=plt.subplots(figsize=(11,3.3))
ax.vlines(actual,0,1,color='#215E91',linewidth=2.1)
for edge in [0,p,2*p]:ax.axvline(edge,linestyle=':',color='gray',alpha=.65)
ax.set_xlim(-2,upto);ax.set_ylim(0,1.22);ax.set_yticks([]);ax.set_xlabel('Starting heap n')
ax.set_title(f'Figure 3 · Proven fixed-parameter residue pattern (k={k}, m=1, period={p})')
ax.text(0,-.29,'Exact recurrence; residues 0, 86, k+87 modulo p. Infinite-n status relies on the certified window + induction.',transform=ax.transAxes,fontsize=8.6)
save(fig,'fig_03_periodicity.png')

# Figure 4: 12 *reported* certified intervals, displayed on log k.
fig,ax=plt.subplots(figsize=(11.6,6.0))
for i,(j,typ,A,lo,hi) in enumerate(REGIMES):
 ax.plot([lo,hi],[i,i],color='#117E83' if typ==0 else '#3D64A7',linewidth=6,solid_capstyle='round')
 ax.plot([lo,hi],[i,i],'o',color='#142E4A',markersize=3)
 ax.text(hi*1.065,i,f'{lo}–{hi}',va='center',fontsize=8)
ax.set_xscale('log');ax.set_xlim(8,33000);ax.set_ylim(-1,len(REGIMES));ax.invert_yaxis()
ax.set_yticks(range(len(REGIMES)))
ax.set_yticklabels([f'j={j}, A={A}, type {typ}' for j,typ,A,lo,hi in REGIMES],fontsize=9)
ax.set_xlabel('k (log scale)');ax.set_title('Figure 4 · Twelve reported computer-assisted parameter intervals')
ax.grid(axis='x',alpha=.24)
ax.text(.5,-.17,'Endpoints independently recertified; interior 10,323-pair corpus was not entirely rerun in this audit.',transform=ax.transAxes,ha='center',fontsize=8.7)
save(fig,'fig_04_parameter_intervals.png')

# Figure 5: universal r(n) from independent finite solver k>max n.
lim=192;codes,_=event_solver(lim+2,1,lim)
a=np.array([1 if c else 0 for c in codes])
fig,ax=plt.subplots(figsize=(11.6,3.4))
ax.step(np.arange(lim+1),a,where='mid',color='#275A81',linewidth=1.2)
ax.fill_between(np.arange(lim+1),a,step='mid',color='#7BB7BC',alpha=.7)
ax.set_ylim(-.12,1.28);ax.set_yticks([0,1],['empty Q_n','nonempty Q_n'])
ax.set_xlabel('n');ax.set_title('Figure 5 · Universal-game nonempty-row binary sequence (0 ≤ n ≤ 192)')
ax.text(0,-.3,'For n≥10: r(2a)=1−r(a); r(2a+1)=1−max(r(a),r(a+1)). Exact finite solver used with k>192.',transform=ax.transAxes,fontsize=8.8)
save(fig,'fig_05_universal_recursion.png')

# Figure 6: status matrix, not a results exaggeration.
labels=['Interval geometry / finite-state periodicity','Universal recurrence / maximal run hierarchy',
        'Theorem B: 21 fixed-k parameter cases','Twelve hierarchy intervals: 10,323 reported pairs',
        'Universal upper-endpoint formula','Global exclusion of other regimes']
statuses=['Symbolic proof','Symbolic proof','Finite certificates + induction',
          'Finite certificates + induction','Conjecture / open','Open']
colors=['#2D7A5D','#2D7A5D','#336D97','#336D97','#B27A32','#A34F4F']
fig,ax=plt.subplots(figsize=(11.7,4.5))
for i,(name,status,col) in enumerate(zip(labels,statuses,colors)):
 y=len(labels)-1-i
 ax.text(.015,y,name,fontsize=9.4,va='center')
 ax.text(.73,y,status,fontsize=9.5,color=col,weight='bold',va='center')
 ax.axhline(y-.45,color='#E1E4E8',lw=.9)
ax.set_xlim(0,1);ax.set_ylim(-.65,len(labels)-.3);ax.axis('off')
ax.set_title('Figure 6 · Evidence status, not a universal proof',pad=12)
save(fig,'fig_06_evidence_status.png')
print('Generated six figures into',OUT)
