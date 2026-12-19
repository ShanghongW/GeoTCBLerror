"""Figure 4. Azimuthal and time means of paired squared-error differences."""
import matplotlib.patheffects as pe
from matplotlib.colors import AsinhNorm
from matplotlib.ticker import AutoMinorLocator
from FigStyle import DATA, np, panel, plt, save, setup


def sections():
    with np.load(DATA/'Fig4.npz') as f:
        x, z, values = f['radius'], f['height'], f['mean']
        np.testing.assert_array_equal(f['cases'], ['constant_6_10', 'affine_6_10'])
        np.testing.assert_array_equal(f['fields'], ['d_perp', 'd_q', 'd_pi'])
    np.testing.assert_allclose(x, np.arange(101)/100)
    np.testing.assert_array_equal(z, np.arange(700, 1101, 100))
    assert values.shape == (2, 3, len(z), len(x)) and np.isfinite(values).all()
    with np.load(DATA/'Fig4_wind.npz') as wind:
        np.testing.assert_array_equal(wind['radius'], x)
        np.testing.assert_array_equal(wind['height'], z)
        ur = wind['ur']
    assert ur.shape == (len(z), len(x)) and np.isfinite(ur).all()
    speeds = [1, 3, 5]
    profile = np.array([np.interp(825, z, col) for col in ur.T])
    anchors = [(np.interp(speed, profile, x), 825) for speed in speeds]

    fig, axes = plt.subplots(2, 3, figsize=(6.9, 4.50), sharex=True, sharey=True,
                             layout='constrained')
    labels = [r'$\langle\delta(h-q)\rangle_{\theta,t}$ ($\mathrm{m^4\,s^{-4}}$)',
              r'$\langle\delta q\rangle_{\theta,t}$ ($\mathrm{m^4\,s^{-4}}$)',
              r'$10^3\,\langle s\,\delta q\rangle_{\theta,t}$ ($\mathrm{m^4\,s^{-6}}$)']
    rows = ['Constant, 10 vs 6', 'Affine, 10 vs 6']
    for j, (limit, width, tick) in enumerate([(650,160,200), (150,3,15), (130,1,10)]):
        norm = AsinhNorm(linear_width=width, vmin=-limit, vmax=limit)
        levels = norm.inverse(np.linspace(0, 1, 201))
        for i in range(2):
            ax = axes[i,j]
            panel(ax, 3*i+j, rows[i] if j == 0 else '', y=1.055)
            ax.set_rasterization_zorder(1.1)
            field = values[i,j]*(1000 if j == 2 else 1)
            assert np.max(np.abs(field)) < limit
            shade = ax.contourf(x, z, field, levels=levels, norm=norm, cmap='RdBu_r', zorder=1)
            if field.min() < 0 < field.max():
                ax.contour(x, z, field, levels=[0], colors='0.24', linewidths=.84, zorder=3)
            ax.axvline(.75, ls=':', lw=.9, c='.2')
            wind_lines = ax.contour(x, z, ur, levels=speeds, colors='#59124e',
                                    linestyles=[(0, (5, 2))], linewidths=.85, zorder=4)
            wind_lines.set_path_effects([pe.withStroke(linewidth=1.5, foreground='white', alpha=.8)])
            for text in ax.clabel(wind_lines, manual=anchors, inline_spacing=2,
                                  fontsize=9, fmt='%d', use_clabeltext=True):
                text.set_path_effects([pe.withStroke(linewidth=1.9, foreground='white')])
            ax.set(xticks=np.linspace(0,1,6), yticks=z, xlim=(0,1), ylim=(700,1100))
            ax.xaxis.set_minor_locator(AutoMinorLocator(4))
            ax.tick_params(labelsize=9.5)
            if not j:
                ax.set_ylabel('Height (m)', fontsize=10.9)
            if i:
                ax.set_xlabel(r'$r/\mathrm{RMW}$', fontsize=11.3)
        bar = fig.colorbar(shade, ax=axes[:,j], orientation='horizontal', aspect=20,
                           shrink=.92, pad=.045, ticks=[-limit,-tick,0,tick,limit], format='%.0f')
        bar.ax.minorticks_off()
        bar.ax.tick_params(labelsize=9.4, pad=1.8)
        bar.set_label(labels[j], fontsize=10.9, labelpad=2)
    return fig


def main():
    setup()
    save(sections(), __file__)


if __name__ == '__main__':
    main()
