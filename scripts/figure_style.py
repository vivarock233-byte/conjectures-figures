"""Conjectures figure helpers. All layout coordinates and stroke widths are points."""
from contextlib import contextmanager
from pathlib import Path
import json
import matplotlib as mpl
from matplotlib import font_manager as fm
from matplotlib.patches import Polygon
from matplotlib.ticker import MaxNLocator
import matplotlib.pyplot as plt

C = json.loads((Path(__file__).resolve().parents[1]/'assets/palette.json').read_text(encoding='utf-8'))
WIDTH = 459.75

@contextmanager
def style(zh=False, fontsize=6.4):
    """Isolated style, usable with regular pyplot plots and grids."""
    fonts = {f.name for f in fm.fontManager.ttflist}
    latin = next((f for f in ['Arial','Helvetica','Liberation Sans'] if f in fonts),'DejaVu Sans')
    fam = [latin]
    if zh:
        cjk = next((f for f in ['Microsoft YaHei','Noto Sans CJK SC','Source Han Sans SC',
                                 'PingFang SC','SimHei','Noto Sans CJK JP','WenQuanYi Zen Hei'] if f in fonts),None)
        if not cjk:
            raise RuntimeError('未找到中文字体。请指定已安装的中文字体，或先使用英文示例。')
        fam.append(cjk)
    with mpl.rc_context({
        'font.family':fam,'font.size':fontsize,'text.color':C['ink'],
        'axes.labelsize':fontsize,'axes.labelcolor':C['ink'],'axes.labelpad':2.8,
        'axes.titlesize':fontsize,'axes.titlepad':4,'axes.grid':False,
        'axes.edgecolor':C['outline'],'axes.spines.right':False,'axes.spines.top':False,
        'axes.linewidth':.48,'axes.facecolor':'white','figure.facecolor':'white',
        'axes.prop_cycle':mpl.cycler(color=[C[k] for k in ['terra','gray_deep','peach','gray_mid','cyan','lilac']]),
        'lines.linewidth':1,'lines.markersize':3.2,'lines.markeredgewidth':.38,
        'patch.linewidth':.4,'legend.frameon':False,'legend.fontsize':fontsize-.6,
        'legend.handlelength':1.3,'legend.handletextpad':.45,'legend.borderaxespad':.2,
        'svg.fonttype':'none','pdf.fonttype':42,'ps.fonttype':42,'savefig.bbox':None,
        'savefig.transparent':False,'mathtext.fontset':'dejavusans',
        **{a+'.'+k:v for a in ['xtick','ytick'] for k,v in
           {'direction':'out','major.width':.45,'major.size':2.3,'major.pad':1.9,
            'labelsize':fontsize-.55,'color':C['ink']}.items()}
    }):
        yield C

def canvas(width=WIDTH,height=430):
    return plt.figure(figsize=(width/72,height/72),dpi=144,layout='none')

def panel(fig,letter,x,y,fontsize=8.5):
    """x and y from top left of full artwork, before export."""
    w,h=fig.get_size_inches()*72
    return fig.text(x/w,1-y/h,letter,ha='left',va='top',weight='bold',fontsize=fontsize,color='black')

def axes(fig,x,y,w,h,diagram=False):
    W,H=fig.get_size_inches()*72
    ax=fig.add_axes([x/W,1-(y+h)/H,w/W,h/H])
    if diagram:
        ax.set(xlim=(0,w),ylim=(h,0))
        ax.set_axis_off()
    else:
        ax.xaxis.set_major_locator(MaxNLocator(4))
        ax.yaxis.set_major_locator(MaxNLocator(4))
    return ax

def gene(ax,start,end,y,height,fill='gold',head=3.5):
    """Pointed gene glyph for a diagram axis. Use actual strand order and correct scale."""
    tip=end-(1 if end>start else -1)*min(head,abs(end-start)*.33)
    h=height/2
    poly=Polygon([(start,y-h),(tip,y-h),(end,y),(tip,y+h),(start,y+h)],
                 closed=True,facecolor=C.get(fill,fill),edgecolor=C['outline'],lw=.38,zorder=3)
    ax.add_patch(poly)
    return poly

def arrow(ax,p,q,dashed=False):
    return ax.annotate('',q,p,arrowprops={'arrowstyle':'-|>','lw':.52,'color':C['ink'],
      'mutation_scale':5,'shrinkA':0,'shrinkB':0,'linestyle':(0,(2.2,1.9)) if dashed else '-'})

def export(fig,stem,dpi=450):
    """Save the specified artboard without auto-cropping or changing panel geometry."""
    stem=Path(stem)
    stem.parent.mkdir(parents=True,exist_ok=True)
    for fmt in ('pdf','svg','png'):
        fig.savefig(str(stem)+'.'+fmt,dpi=dpi,facecolor='white',bbox_inches=None)
