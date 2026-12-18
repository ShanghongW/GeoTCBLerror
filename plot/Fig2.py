"""Figure 2. Full-stress transfer rate and backscatter frequency on the central section."""
from FigStyle import INK, DATA, panel, plt, np, setup, save
from matplotlib import patheffects as pe
from matplotlib.patches import Rectangle
from matplotlib.ticker import MultipleLocator


def section():
    with np.load(DATA/'Fig2.npz') as src:
        x,z,w,rmw=(src[k] for k in ('x','z','work','rmw'))
    assert w.shape==(36,16,len(x)) and np.isfinite(w).all()
    fig,axes=plt.subplots(1,2,figsize=(6.9,3.03),sharey=True,layout='constrained')
    settings=[(w.mean(0),r'$\langle\Pi^{\mathrm{tot}}\rangle_t$ ($\mathrm{m^2\,s^{-3}}$)',
               np.linspace(-1.,1.,161),np.linspace(-1,1,5),'RdBu_r','%.1f'),
              ((w<0).mean(0),r'$P_t(\Pi^{\mathrm{tot}}<0)$',np.linspace(0,1,101),np.linspace(0,1,6),'YlOrRd','%.1f')]
    for j,(ax,(values,lab,levels,ticks,cmap,fmt)) in enumerate(zip(axes,settings)):
        panel(ax,j)
        ax.set_rasterization_zorder(1.1)
        assert values.min()>=levels[0] and values.max()<=levels[-1]
        cf=ax.contourf(x,z,values,levels=levels,cmap=cmap,zorder=1)
        if not j:
            ax.contour(x,z,values,levels=[-.01,.60],colors=['.34','white'],
                       linestyles=['--','-'],linewidths=.91,zorder=2)
        # Only guides use mean RMW. All fitted points used their instantaneous RMW.
        a=rmw.mean()
        for x0,x1,lo,hi in [(-1.75*a,-.75*a,z[0],500),(.75*a,1.75*a,z[0],500),(-a,a,700,1200)]:
            frame=Rectangle((x0,lo),x1-x0,hi-lo,fc='none',ec=INK,lw=1.25,ls=(0,(3.4,1.8)),zorder=4)
            frame.set_path_effects([pe.Stroke(linewidth=2.85,foreground='white'),pe.Normal()])
            ax.add_patch(frame)
        for x0,y0,i in [(-1.25*a,603,1),(1.25*a,603,1),(0,1320,2)]:
            text=ax.text(x0,y0,rf'$\mathcal{{R}}_{i}$',fontsize=12.4,va='center',ha='center')
            text.set_path_effects([pe.Stroke(linewidth=2.8,foreground='white'),pe.Normal()])
        ax.set(xlim=(-24,24),ylim=(z[0],1500),xticks=np.arange(-20,21,10),yticks=[250,500,750,1000,1250,1500])
        ax.set_xlabel('$x$ (km)',labelpad=1.5)
        ax.yaxis.set_minor_locator(MultipleLocator(50))
        bar=fig.colorbar(cf,ax=ax,orientation='horizontal',ticks=ticks,format=fmt,aspect=28,pad=.066,shrink=.98)
        bar.ax.tick_params(labelsize=9.7,pad=2,length=2.6)
        bar.ax.minorticks_off()
        bar.set_label(lab,fontsize=11.4,labelpad=2.)
    axes[0].set_ylabel('$z$ (m)')
    return fig


def main():
    setup()
    save(section(), __file__)


if __name__ == '__main__':
    main()
