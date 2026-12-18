"""Figure 1. Local projection and two complementary two-point stress models."""
from FigStyle import DATA, INK, RED, BLUE, arrow, panel, plt, np, setup, save
from matplotlib.patches import Arc
from matplotlib.ticker import MultipleLocator


def rightangle(ax,p,u,v,a):
    x,y=[a*w/np.linalg.norm(w) for w in [u,v]]
    ax.plot(*np.array([p+x,p+x+y,p+y]).T,color=INK,lw=.9,zorder=5)

def local(ax, data):
    ax.set(xlim=(-.2,1.19),ylim=(-.2,1.19),xticks=[],yticks=[])
    x,y=data["local_error"]
    ax.plot(*data["local_arc"].T,color=BLUE,lw=1.55)
    ax.axvline(x,color=RED,ls=(0,(4,2)),lw=1.4)
    arrow(ax,(0,0),(1.14,0),size=9,lw=.9)
    arrow(ax,(0,0),(0,1.15),size=9,lw=.9)
    arrow(ax,(0,0),(x,y),size=11,lw=1.55)
    ax.plot([0,x,x],[0,0,y],color=INK,lw=1.2)
    arrow(ax,(0,0),(.68*x,0),size=8,lw=1.05)
    arrow(ax,(x,0),(x,.68*y),size=8,lw=1.05)
    ax.add_patch(Arc((0,0),.61,.61,theta1=0,theta2=np.degrees(np.arctan2(y,x)),color=INK,lw=.85))
    rightangle(ax,np.array([x,0]),np.array([-1.,0]),np.array([0.,1.]),.078)
    for pos,label,align in [((-.07,-.08),'0','center'),((-.095,1.08),r'\hat n','center'),
           ((1.11,-.096),r'\widehat A','center'),((.40,-.08),r'e_\parallel','center'),
           ((.72,.25),r'e_\perp','right'),((.33,.40),'e','center'),((.42,.128),r'\psi','center')]:
        ax.text(*pos,'$'+label+'$',ha=align,va='center',fontsize=12)
    ax.text(.21,1.035,'$h$',color=BLUE,ha='center',fontsize=12)
    ax.text(.875,.93,r'$s q$',color=RED,fontsize=12)


def uniform(ax, data):
    fits = data["uniform_fits"]
    ax.set(xlim=(-.08, 1.08), ylim=(-1.07, .09))
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(MultipleLocator(.5))
    ax.set_xlabel(r"$b$", fontsize=12, labelpad=.5)
    ax.set_ylabel(r"$c$", fontsize=12, rotation=0, va="center", labelpad=9)
    ax.axhline(0, color=INK, lw=1.)
    ax.plot(*data["uniform_contour"].T, color=BLUE, lw=1.55)
    for j, (x, y) in enumerate(fits[:, 1:3]):
        ax.axvline(x, color=RED, lw=1.4, ls=(0, (4, 2)), alpha=1 if j else .67)
        ax.plot(x, y, marker="o", ms=5., mec=INK, mfc=INK if j else "white", zorder=6)
    ax.text(.165, -.055, r"$P_2$", ha="right", va="top", fontsize=12)
    ax.text(.57, -.52, r"$P_3$", va="center", fontsize=12)
    ax.text(.865, -.43, r"$J_\tau$", color=BLUE, fontsize=12)
    ax.text(.57, -.73, r"$J_\Pi$", color=RED, fontsize=12)
    ax.text(.95, -.045, r"$c=0$", ha="right", va="top", fontsize=11.4)


def nonuniform(ax, data):
    START, END = data["points"]
    TANGENT = data["tangent"]
    ax.set(xlim=(5.9, 13.9), ylim=(-6.1, 1.9))
    for axis in (ax.xaxis, ax.yaxis):
        axis.set_major_locator(MultipleLocator(2))
    ax.axhline(0, color=".72", lw=.8, zorder=0)
    for curves, (col, ls) in zip(data["contours"], [(BLUE, "-"), (RED, (0, (4, 2)))]):
        for j, xy in enumerate(curves):
            ax.plot(*xy.T, color=col, alpha=1. if j else .55,
                    lw=1.62 if j else 1.05, ls=ls)
    line = data["line"]
    ax.plot(*line.T, color=INK, lw=1.)
    ax.plot([0, END[0]], [0, END[1]], color=INK, lw=.9, ls=":")
    for p, fc in [(START, "white"), (END, INK)]:
        ax.plot(*p, marker="o", ms=5., mfc=fc, mec=INK, mew=1., zorder=9)
    rightangle(ax, END, -END, TANGENT, .45)
    ax.text(10.52, .38, r"$P_0$", fontsize=12, va="bottom")
    ax.text(7.94, -3.95, r"$P_*$", fontsize=12, ha="right", va="top")
    stress, transfer = data["gradients"]
    for normal, col in [(stress, BLUE), (transfer, RED)]:
        arrow(ax, END, END+2.18*normal/np.linalg.norm(normal), color=col, size=11, lw=1.6)
    ax.text(11.53, -3.18, r"$\nabla J_\tau$", ha="center", va="center", color=BLUE, fontsize=11.7)
    ax.text(10.2, -5.35, r"$\nabla J_\Pi$", ha="left", va="center", color=RED, fontsize=11.7)
    ax.set_xlabel("$x$", fontsize=12, labelpad=.5)
    ax.set_ylabel("$y$", fontsize=12, rotation=0, labelpad=6, va="center")


def geometry(data):
    fig, axes = plt.subplots(1, 3, figsize=(6.9, 2.43),
                             width_ratios=[.95, 1.21, 1.12], layout="constrained")
    for j, (ax, render) in enumerate(zip(axes, (local, uniform, nonuniform))):
        ax.set_aspect("equal", adjustable="box")
        panel(ax, j, y=1.045)
        ax.tick_params(labelsize=9.6, length=2.8, pad=2)
        render(ax, data)
    fig.canvas.draw()
    for ax in axes:
        a = ax.transData.transform(np.eye(2)) - ax.transData.transform([0,0])
        np.testing.assert_allclose(a[0,0], a[1,1], rtol=1.e-10)
    return fig


def main():
    setup()
    with np.load(DATA / "Fig1.npz", allow_pickle=False) as data:
        save(geometry(data), __file__)


if __name__ == "__main__":
    main()
