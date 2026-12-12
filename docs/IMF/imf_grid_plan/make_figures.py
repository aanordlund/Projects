import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Patch
from pathlib import Path
P=Path(__file__).parent/'figures'; P.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})
# Rows run from coarse to fine. Entries indicate proposed phases, not completion status.
colors={'Pilot':'#D4E8FA','Matched':'#C9E6DA','Feasibility':'#F9DDA9','Extend':'#E9EDF2','Diagnostic':'#E9DDF2','Deferred':'#FAFAFA'}
plan=[['Extend','Extend','Extend','Deferred'],['Matched','Pilot','Matched','Matched'],['Matched','Pilot','Matched','Feasibility'],['Matched','Pilot','Matched','Matched'],['Diagnostic','Diagnostic','Diagnostic','Deferred'],['Diagnostic','Diagnostic','Deferred','Deferred']]
steps={(1,1):'1',(3,1):'2',(2,1):'3',(2,0):'4a',(2,2):'4b',(2,3):'4c'}
fig,ax=plt.subplots(figsize=(10.7,6.65)); fig.subplots_adjust(left=.215,right=.97,top=.76,bottom=.22)
for i,r in enumerate(range(5,11)):
 for j in range(4):
  p=plan[i][j]; ax.add_patch(Rectangle((j-.48,i-.46),.96,.92,facecolor=colors[p],edgecolor='#d0d5da',lw=.8))
  ax.text(j,i-.09,f'{7+j+r}',ha='center',va='center',fontsize=17,fontweight='semibold',color='#182b3a')
  if (i,j) in steps: ax.text(j,i+.25,'Start '+steps[i,j],ha='center',va='center',fontsize=9,color='#304d62')
ax.set_xlim(-.5,3.5); ax.set_ylim(5.5,-.5); ax.set_aspect('auto'); ax.set_xticks(range(4),['8','11.31','16','22.63']); ax.xaxis.tick_top(); ax.tick_params(axis='both',length=0,pad=9)
dx=2.56*206264.806247/120
ax.set_yticks(range(6),[f'{dx/2**r:6.2f} AU   |   r={r}' for r in range(5,11)])
for s in ax.spines.values():s.set_visible(False)
fig.text(.215,.95,'IMF simulation grid',fontsize=22,fontweight='bold',color='#182b3a')
fig.text(.215,.898,'Match physical resolution across Mach numbers',fontsize=12,color='#43596b')
fig.text(.59,.82,'Target sonic Mach number',ha='center',fontsize=12,fontweight='medium')
fig.text(.04,.785,'Minimum cell size',fontsize=10,color='#43596b')
fig.text(.215,.176,'Cell labels: levelmax; r = AMR depth above root. Root levels: 7, 8, 9, 10.',fontsize=9,color='#43596b')
handles=[Patch(facecolor=colors[k],edgecolor='#d0d5da',label=l) for k,l in [('Pilot','Initial Mach 11.31 pilot'),('Matched','Core matched-resolution grid'),('Feasibility','High-Mach feasibility'),('Extend','Coarse extension if useful'),('Diagnostic','Fine diagnostic, conditional'),('Deferred','Deferred')]]
fig.legend(handles=handles,loc='lower center',bbox_to_anchor=(.56,.035),ncol=3,frameon=False,fontsize=9.5,columnspacing=1.5,handlelength=1.5)
for fmt in ['svg','png']:fig.savefig(P/f'run_matrix.{fmt}',dpi=190,bbox_inches='tight',pad_inches=.18)
plt.close(fig)
# Scientific concept, not synthetic data: plot empty axes and illustrative sampling lines with placeholder y values and explicit annotation.
fig,axs=plt.subplots(1,2,figsize=(11,4.85),gridspec_kw={'wspace':.34});fig.subplots_adjust(left=.095,right=.98,top=.79,bottom=.23)
fig.text(.095,.94,'Two complementary convergence tests',fontsize=21,fontweight='bold',color='#182b3a')
fig.text(.095,.882,'Illustrative curves only — no simulation results or predicted Mach trend.',fontsize=11,color='#43596b')
cols=['#2176a5','#23877d','#b97526','#8a61a0']; xs=np.arange(3); ys=np.array([[.80,.65,.63],[.65,.50,.48],[.50,.35,.33],[.35,.20,.18]])
a=axs[0]
for j in range(4): a.plot(xs,ys[j],'-o',color=cols[j],label=f'Mach {[8,11.31,16,22.63][j]}',lw=2,ms=6)
a.set_xticks(xs,['68.75','34.38','17.19']);a.set_xlim(-.12,2.12);a.set_ylim(.08,.9);a.set_yticks([]);a.set_xlabel('Minimum cell size (AU)  → finer');a.set_ylabel('IMF peak mass (schematic)');a.set_title('A  |  Convergence at fixed Mach',loc='left',fontsize=12,fontweight='bold',pad=12);a.legend(frameon=False,fontsize=8.5,loc='upper right',ncol=2)
a=axs[1]; mc=['#82939e','#3478ad','#174f75'];
for i in range(3):a.plot(np.arange(4),ys[:,i],'-o',color=mc[i],label=f'{dx/2**(i+6):.2f} AU',lw=2,ms=6)
a.set_xticks(range(4),['8','11.31','16','22.63']);a.set_xlim(-.12,3.12);a.set_ylim(.08,.9);a.set_yticks([]);a.set_xlabel('Target Mach number (log-spaced)');a.set_ylabel('IMF peak mass (schematic)');a.set_title('B  |  Mach trend at fixed resolution',loc='left',fontsize=12,fontweight='bold',pad=12);a.legend(frameon=False,fontsize=9,loc='upper right')
fig.text(.095,.08,'Compare peak masses and uncertainties as resolution increases.',fontsize=9.3,color='#43596b');fig.text(.56,.08,'Compare the Mach dependence across matched resolutions.',fontsize=9.3,color='#43596b')
for fmt in ['svg','png']:fig.savefig(P/f'convergence_strategy.{fmt}',dpi=190,bbox_inches='tight',pad_inches=.18)
plt.close(fig)
