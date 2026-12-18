"""Common typography, frames and export settings at double-column width."""
from pathlib import Path
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'
FIGURES = ROOT / 'figures'
BLUE,RED,GREEN,PURPLE,INK='#2166ac','#b2182b','#108563','#762a83','#202020'
REGIONS=['eyewall_low','inner_upper']

def setup():
    mpl.rcParams.update({
        'figure.facecolor':'white','savefig.facecolor':'white','font.family':'DejaVu Sans',
        'font.size':9.2,'mathtext.fontset':'stix','mathtext.default':'it',
        'axes.labelsize':11.4,'xtick.labelsize':9.8,'ytick.labelsize':9.8,
        'axes.linewidth':.84,'lines.linewidth':1.35,'lines.markersize':4.5,
        'axes.grid':False,'legend.fontsize':8.8,'legend.frameon':False,
        'xtick.direction':'out','ytick.direction':'out','xtick.top':True,'ytick.right':True,
        'xtick.major.size':3.,'ytick.major.size':3.,'xtick.major.width':.84,'ytick.major.width':.84,
        'xtick.minor.size':1.55,'ytick.minor.size':1.55,'xtick.minor.width':.78,'ytick.minor.width':.78,
        'xtick.minor.visible':True,'ytick.minor.visible':True,'patch.linewidth':.8,
        'axes.spines.top':True,'axes.spines.right':True,'pdf.fonttype':42,'ps.fonttype':42,
        'pdf.use14corefonts':False,'savefig.dpi':450,'path.simplify':False,
    })

def panel(ax,idx,extra='',y=1.035):
    ax.text(.003,y,'('+chr(97+idx)+')'+('  '+extra if extra else ''),
            transform=ax.transAxes,fontsize=10.5,ha='left',va='bottom')
    for s in ax.spines.values():
        s.set_visible(True)
    if ax.get_xscale()=='linear':
        ax.xaxis.set_minor_locator(AutoMinorLocator(4))
    if ax.get_yscale()=='linear':
        ax.yaxis.set_minor_locator(AutoMinorLocator(4))
    ax.tick_params(top=True,right=True,pad=2.5)

def arrow(ax,a,b,color=INK,size=10,lw=1.35):
    ax.annotate('',xy=b,xytext=a,zorder=7,arrowprops=dict(arrowstyle='-|>',mutation_scale=size,
                       color=color,lw=lw,shrinkA=0,shrinkB=0))

def save(fig, script):
    """Keep figure and script stems identical, independent of the working directory."""
    FIGURES.mkdir(exist_ok=True)
    stem = Path(script).stem
    fig.canvas.draw()
    for ax in fig.axes:
        if ax.get_label()!='<colorbar>':
            assert all(line.get_visible() for line in ax.spines.values())
    for ext in ('pdf','png'):
        kw={'metadata':{'CreationDate':None,'ModDate':None,'Creator':'Matplotlib'}} if ext=='pdf' else {}
        fig.savefig(FIGURES / f'{stem}.{ext}',dpi=600 if ext=='pdf' else 300,bbox_inches='tight',pad_inches=.052,**kw)
    plt.close(fig)
