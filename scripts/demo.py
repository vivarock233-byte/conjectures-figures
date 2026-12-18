# /// script
# requires-python = ">=3.10"
# dependencies = ["matplotlib>=3.8", "numpy>=1.24"]
# ///
"""Standalone example. Aggregate data from the 2026-12-18 catalog snapshot, not a live feed."""
import argparse
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import numpy as np
from matplotlib.patches import Rectangle, Polygon, Circle
from matplotlib.colors import LinearSegmentedColormap
from figure_style import C,style,canvas,panel,axes,gene,arrow,export

# Rows follow the eight official sections. Columns are overlapping source tags.
tot=np.array([44,60,43,3,33,33,33,21])
counts=np.array([[43,35,23,16,5,6,1,0,0],[55,45,25,21,20,0,0,0,0],
 [34,29,39,4,1,1,3,3,0],[0,2,3,1,0,0,1,0,0],[30,29,19,4,6,1,0,4,0],
 [31,29,23,8,6,1,0,0,0],[32,9,10,27,20,5,0,1,0],[19,15,17,8,2,2,1,3,3]])
statuses=np.array([[1,3,2,0,4,2,4,2],[0,2,0,0,0,1,1,0]])
assert tot.sum()==270 and list(statuses.sum(1))==[18,4] and np.all(counts<=tot[:,None])
def text(a,x,y,s,fs=6.15,**kw):
    a.text(x,y,s,fontsize=fs,ha='center',va='center',**kw)
def line(a,x,y,u,v,color='ink',lw=.45):
    a.plot([x,u],[y,v],lw=lw,color=C[color])
def box(a,x,y,w,h,c):
    a.add_patch(Rectangle((x,y),w,h,facecolor=C[c],edgecolor=C['outline'],lw=.38))

def draw(zh):
    def T(en,cn):return cn if zh else en
    fig=canvas(height=380)
    panel(fig,'a',4,2)
    a=axes(fig,9,7,444,66,True)
    for i,(s,k) in enumerate(zip(T(['raw DNA','gene clusters','structures'],['原始 DNA','基因簇','结构']),['cyan','gold','lilac'])):
        y=16+14*i
        a.add_patch(Circle((9,y),5,fc=C[k],ec=C['outline'],lw=.36))
        if i==0:
            t=np.linspace(-3,3,30)
            for sign in [1,-1]:a.plot(9+t,y+sign*np.sin(t)*2,color='k',lw=.39)
        elif i==1:
            for d in [-2,0,2]:line(a,6.5,y+d,11.5,y+d,lw=.75)
        else:
            a.plot([6.5,10.7,11.4,6.5],[y+1,y-2.2,y+2,y+1],color='k',lw=.4,marker='o',ms=1.4)
        a.text(17,y,s,va='center',fontsize=6.05)
    for l,r in [(63,86),(120,162),(198,238),(274,318),(353,392)]:arrow(a,(l,30),(r,30))
    for x,name,number in zip([103,180,256,335,411],
        T(['record','prioritize','post for review','expert review','publish'],['记录线索','筛选','提交讨论','专家审查高分项','公开收录']),
        T(['~2.3 million','~331,000','~60,000','~690','270'],['约 230 万','约 33.1 万','约 6 万','约 690','270'])):
        text(a,x,8,name);text(a,x,54,number)
    for x in [103,256,411]:
        for shift in (5,2.5,0):
            box(a,x-10+shift,21-shift,15,21, 'cream' if x==411 else 'ice')
        for j in range(4):line(a,x-7,25+j*4,x+2-(j%2)*2,25+j*4,'rust' if x==411 else 'cyan',.53)
    a.add_patch(Polygon([(166,19),(194,19),(183,32),(183,41),(177,41),(177,32)],fc=C['ice'],ec='black',lw=.4))
    for x,y in [(171,21),(180,22),(177,25),(181,29),(188,21),(180,33),(180,38),(184,25)]:
        a.add_patch(Circle((x,y),.85,fc=C['gray_mid'],ec=C['ink'],lw=.2))
    for x,dy in [(325,1),(345,1),(335,6)]:
        a.add_patch(Polygon([(x-6,35+dy),(x-6,30+dy),(x-4,27+dy),(x+4,27+dy),(x+6,30+dy),(x+6,35+dy)],fc=C['context'],ec='black',lw=.35))
        a.add_patch(Circle((x,22+dy),4.1,fc=C['context'],ec='black',lw=.35))
    labels=T(['genetic codes','gene editors','splicing','central dogma','chromosomes','mobile DNA','cellular complexity','animals & humans'],
             ['遗传密码','基因编辑','剪接','中心法则','染色体','移动 DNA','细胞复杂性','动物与人类'])
    y=np.arange(8)
    for l,x in zip('bcd',[4,153,338]):panel(fig,l,x,79)
    b=axes(fig,68,101,72,108)
    b.barh(y,tot,height=.65,facecolor=C['control'],ec=C['outline'])
    b.set(yticks=y,yticklabels=labels,ylim=(7.5,-.5),xticks=[0,20,40,60],xlim=(0,64),xlabel=T('catalog entries','条目数'))
    b.tick_params(axis='y',length=0,pad=3)
    for yy,n in enumerate(tot):b.text(n+1,yy,str(n),va='center',fontsize=5.7)
    c=axes(fig,163,101,154,108)
    cmap=LinearSegmentedColormap.from_list('share',[C['paper'],C['cream'],C['gold']])
    c.pcolormesh(np.arange(10),np.arange(9),counts/tot[:,None],cmap=cmap,vmin=0,vmax=1,edgecolors='white',linewidth=.55)
    c.set(ylim=(8,0),xlim=(0,9),xticks=np.arange(9)+.5,yticks=[])
    c.set_xticklabels(T(['genome','DNA','RNA','protein','structure','MS','Ribo-seq','single cell','genetics'],
                         ['基因组','DNA','RNA','蛋白库','结构','质谱','核糖体','单细胞','人类遗传']),rotation=45,ha='right',rotation_mode='anchor')
    for sp in c.spines.values():sp.set_visible(False)
    c.tick_params(length=0)
    for i,j in np.ndindex(counts.shape):text(c,j+.5,i+.5,str(counts[i,j]),5.5)
    cb=axes(fig,321,101,4,108)
    cb.imshow(np.linspace(1,0,256)[:,None],extent=(0,1,0,1),aspect='auto',cmap=cmap)
    cb.set(xticks=[],yticks=[0,.5,1],yticklabels=['0','50','100'])
    cb.yaxis.tick_right();cb.tick_params(length=0,labelsize=5.2)
    for sp in cb.spines.values():sp.set_visible(False)
    fig.text(243/459.75,1-90/380,T('number, entries     color, share (%)','数字为条目数，底色为该主题内占比（%）'),ha='center',va='center')
    d=axes(fig,354,101,97,108)
    for j,(col,marker,name) in enumerate(zip(['terra','gold'],['o','s'],T(['in testing','supported'],['测试中','实验支持']))):
        d.scatter(statuses[j],y-.16+j*.32,s=10,marker=marker,c=C[col],edgecolors='black',linewidths=.35,label=name)
    d.set(xlim=(-.25,4.25),ylim=(7.5,-.5),xticks=range(5),yticks=[],xlabel=T('entries by status','各状态条目数'))
    d.spines['left'].set_visible(False)
    d.legend(loc='lower center',bbox_to_anchor=(.5,1.015),ncol=2,columnspacing=.45,fontsize=5.5)
    panel(fig,'e',4,252);panel(fig,'f',292,252)
    e=axes(fig,13,261,263,110,True)
    text(e,128,5,T('E. coli   /   ebg region, schematic','大肠杆菌 ebg 区域（示意，未按比例）'),6.5,style='normal' if zh else 'italic')
    line(e,7,31,255,31)
    for l,r,g,k in [(10,36,'ebgR','context'),(39,100,'ebgA','gold'),(101,116,'ebgC','cream'),(119,153,'ygjI','ice'),(156,191,'ygjJ','context'),(194,251,'ygjK','lilac')]:
        gene(e,l,r,31,9,k);text(e,(l+r)/2,20,g,6.05,style='italic')
    for x,s,k in [(44,'YgjK','lilac'),(113,'YgjI','ice'),(209,'EbgAC','gold')]:
        yc=49 if x==209 else 59.5
        box(e,x-14,yc-5.5,28,11,k);text(e,x,yc,s)
    for x,y1,x2,y2,ds in [(59,59.5,98,59.5,True),(128,59.5,164,59.5,True),(196,59.5,223,59.5,False)]:arrow(e,(x,y1),(x2,y2),ds)
    text(e,44,77,T('glycan processing?','糖链加工？'))
    text(e,113,77,T('Gal-Hyl import?','Gal-Hyl 输入？'))
    text(e,180,59.5,'Gal-Hyl')
    text(e,244,59.5,T('galactose\n+ Hyl','半乳糖 + Hyl'))
    text(e,209,77,T('Hyl, hydroxylysine','Hyl 为羟赖氨酸'),5.7)
    text(e,129,103,T('dashed, proposed route      solid, in vitro activity','虚线为推测路径，实线为体外活性'),5.9)
    f=axes(fig,324,280,116,71)
    f.set(ylim=(0,50),xlim=(-.5,1.5),xticks=[0,1],xticklabels=T(['5 min','18 h'],['5 分钟','18 小时']),
          yticks=[0,10,20,30,40,50],ylabel=T('Gal-Hyl cleaved (%)','Gal-Hyl 水解比例（%）'))
    for j,(lo,hi) in enumerate([(20,33),(25,40)]):
        box(f,j-.085,lo,.17,hi-lo,'gold');text(f,j,hi+4,f'{lo}–{hi}',5.8)
    f.set_title(T('EbgAC   /   estimated range','EbgAC  /  估计范围'))
    return fig

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--zh',action='store_true')
    args=p.parse_args()
    stem = args.out / ('example-zh' if args.zh else 'example-en')
    if any(stem.with_suffix(ext).exists() for ext in ('.pdf', '.svg', '.png')):
        p.error('已有同名图，请指定新的输出目录。' if args.zh else 'Output exists. Choose a different directory.')
    with style(args.zh):
        export(draw(args.zh), stem)
