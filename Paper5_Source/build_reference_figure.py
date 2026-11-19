from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
# Use system-supplied font family; no font binaries are distributed.
from matplotlib.ticker import MultipleLocator
R=Path(__file__).resolve().parent
x=json.loads((R/'reference_counts.json').read_text());order=['quantstats','ffn','riskfolio','pyportfolioopt','skfolio','vectorbt','empyrical','finquant'];names=['QuantStats','ffn','Riskfolio-Lib','PyPortfolioOpt','skfolio','vectorbt','empyrical-reloaded','FinQuant']
plt.rcParams.update({'font.family':'Liberation Sans','font.size':9.4,'pdf.fonttype':42,'svg.fonttype':'none','axes.labelcolor':'#1E293B','text.color':'#1E293B','xtick.color':'#526174','ytick.color':'#1E293B'})
fig,ax=plt.subplots(figsize=(6.7,3.8));colors=['#0284C7','#E2E8F0','#F43F5E'];labels=['Concordant point reference (11)','Both unresolved (20)','Different resolution (1)'];left=[0]*8
for k in range(3):
 vals=[x[p][k] for p in order];ax.barh(range(8),vals,left=left,height=.65,color=colors[k],edgecolor='white',linewidth=.7,label=labels[k])
 for i,(v,l) in enumerate(zip(vals,left)):
  if v:ax.text(l+v/2,i,str(v),ha='center',va='center',fontweight='bold',fontsize=9.4,color='white' if k in (0,2) else '#1E293B')
 left=[l+v for l,v in zip(left,vals)]
ax.set_yticks(range(8),names);ax.invert_yaxis();ax.set_xlim(0,4);ax.xaxis.set_major_locator(MultipleLocator(1));ax.set_xlabel('Metric cases within each project (four per project)',labelpad=7);ax.set_axisbelow(True);ax.xaxis.grid(True,color='#E2E8F0',lw=.6)
for side in ['top','right','left']:ax.spines[side].set_visible(False)
ax.spines['bottom'].set_color('#CBD5E1');ax.tick_params(axis='y',length=0,pad=6);ax.legend(loc='lower left',bbox_to_anchor=(-.30,1.05),ncol=2,frameon=False,fontsize=8.3,handlelength=1.4,columnspacing=1.3)
fig.subplots_adjust(left=.235,right=.98,bottom=.17,top=.82)
for fmt in ['pdf','svg','png']:
 p=R/'figures'/('Figure_4_Reference_Reconstruction.'+fmt);fig.savefig(p,dpi=600 if fmt=='png' else None,facecolor='white')
plt.close(fig)
