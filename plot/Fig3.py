"""Figure 3. Error ratios for complete stress fits, relative to six generators within each region and law."""
import pandas as pd
from matplotlib.ticker import FixedLocator, NullFormatter, NullLocator
from FigStyle import BLUE, RED, REGIONS, DATA, panel, plt, np, setup, save


def factors():
    data = pd.read_csv(DATA / "Fig3.csv")
    assert len(data) == 20 and data.delta_m.eq(3000).all()
    fig, axes = plt.subplots(2, 2, figsize=(6.9, 4.32), sharex=True, sharey=True,
                             layout="constrained")
    ticks = [.5, .6, .8, 1, 1.25, 1.5, 2]
    minor = [.45, .55, .65, .7, .75, .85, .9, .95, 1.1, 1.2, 1.3, 1.4, 1.6, 1.7, 1.8, 1.9, 2.1]
    for i, law in enumerate(("constant", "affine")):
        for j, region in enumerate(REGIONS):
            ax = axes[i,j]
            f = data[data.region.eq(region) & data.law.eq(law)].sort_values("N")
            np.testing.assert_array_equal(f.N, np.arange(6,11))
            np.testing.assert_allclose(f.E_parallel * f.Gamma_s_minus2, f.J_pi_dev, rtol=1.e-10)
            ax.set_yscale("log")
            panel(ax, 2*i+j, rf"$\mathcal{{R}}_{j+1}$   " + law.capitalize() + " coefficients", y=1.045)
            ax.axhline(1, color=".5", lw=.95, ls=":", zorder=0)
            for field, color, style, marker, label in (
                ("J_tau", BLUE, "--", "s", r"$J_\tau(N)/J_\tau(6)$"),
                ("J_pi_dev", RED, "-", "o", r"$J_\Pi(N)/J_\Pi(6)$")
            ):
                y = f[field+"_ratio"]
                np.testing.assert_allclose(y, f[field] / f.loc[f.N.eq(6), field].item())
                assert y.between(.42, 2.16).all()
                ax.plot(f.N, y, ls=style, marker=marker, lw=1.4, color=color,
                        mfc="white" if marker=="s" else RED, mew=1.,
                        ms=5.1 if marker=="s" else 3.8, label=label, zorder=3 if marker=="o" else 2)
            ax.set(xlim=(5.82,10.18), ylim=(.42,2.16), xticks=np.arange(6,11))
            ax.set_yticks(ticks, labels=[f"{x:g}" for x in ticks])
            ax.yaxis.set_minor_locator(FixedLocator(minor))
            ax.yaxis.set_minor_formatter(NullFormatter())
            ax.xaxis.set_minor_locator(NullLocator())
            if not j:
                ax.set_ylabel("Error ratio")
            if i:
                ax.set_xlabel(r"Number of generators, $N$")
    fig.legend(*axes[0,0].get_legend_handles_labels(), loc="outside upper center",
               ncols=2, columnspacing=2.4, handlelength=3, fontsize=11.6, borderaxespad=.05)
    return fig


def main():
    setup()
    save(factors(), __file__)


if __name__ == "__main__":
    main()
