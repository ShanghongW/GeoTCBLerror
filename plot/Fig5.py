"""Figure 5. Cumulative signed changes in the upper core on the original grid."""
import pandas as pd
from FigStyle import BLUE, RED, DATA, panel, plt, np, setup, save


def profiles():
    data = pd.read_csv(DATA / "Fig5.csv")
    x = data["sigma"].to_numpy()
    assert (np.diff(x) > 0).all() and x[0] == 0 and x[-1] == 12
    fig, axes = plt.subplots(1, 2, figsize=(6.9, 2.6), sharex=True, layout="constrained")
    cases = (("constant_6_10", "Constant, 10 vs 6"), ("affine_6_10", "Affine, 10 vs 6"))
    scales = [((-14, 110), [0, 25, 50, 75, 100]), ((-16, 21), [-10, 0, 10, 20])]
    for i, (ax,(name,label)) in enumerate(zip(axes,cases)):
        panel(ax,i,label,y=1.05)
        ax.axhline(0.,color=".35",lw=.95,zorder=0)
        for key, colour, style, var in (("q",BLUE,"--","q"),("Pi",RED,"-",r"\Pi")):
            y = data[f"{name}_{key}"].to_numpy()
            np.testing.assert_allclose(y[-2], y[-1], atol=1e-9)
            assert y.min() > scales[i][0][0] and y.max() < scales[i][0][1]
            ax.plot(x, y, color=colour, ls=style, lw=1.55, label=rf"$C_{{{var}}}$")
            ax.plot(x[-1],y[-1],marker="s" if key=="q" else "o",mec=colour,
                    mfc="white" if key=="q" else colour, ms=4.1, mew=.95, clip_on=False)
        ax.set(xlim=(0,12.5), xticks=[0,3,6,9,12], ylim=scales[i][0], yticks=scales[i][1])
        ax.set_xlabel(r"Strain intensity threshold, $\sigma$")
    axes[0].set_ylabel("Cumulative change (%)")
    fig.legend(*axes[0].get_legend_handles_labels(),loc="outside upper center",
               ncols=2,columnspacing=2.,handlelength=2.9,fontsize=11.6,borderaxespad=.07)
    return fig


def main():
    setup()
    save(profiles(), __file__)


if __name__=="__main__":
    main()
