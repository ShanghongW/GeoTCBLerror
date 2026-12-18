"""One-panel error geometry for the unequal-strain example, equation (2.4b)."""

from matplotlib import patheffects as pe
from matplotlib.collections import PolyCollection
from matplotlib.colors import to_rgb

from FigStyle import DATA, FIGURES, np, plt, setup

with np.load(DATA / "Fig1.npz", allow_pickle=False) as model:
    START, END = model["points"]
    TANGENT = model["tangent"]

PAPER = 'The geometry of stress and energy-transfer errors in turbulence closures'
BACKGROUND = '#020917'
INK = '#fff9e9'
STRESS = '#8bf6ff'
TRANSFER = '#ffaf55'
SIZE = (12., 10.)
SCALE = SIZE[0] / 8.4
# Show the lower arc without distorting the circle or the normal directions.
FRAME = (3.32, 15.92, -8.50, 2.00)
ARROW_LENGTH = 3.9
RIGHT_ANGLE_SIZE = .83


def mix(a, b, t):
    return (1 - t) * np.array(to_rgb(a)) + t * np.array(to_rgb(b))


def stroke(ax, xy, colour, width, order, opacity=1.):
    ax.plot(*xy, color=colour, lw=SCALE*width, alpha=opacity,
            zorder=order, solid_capstyle='round')


def family(ax, weights, core, near, far, spacing, side):
    """Draw exact levels of r = sqrt(2 J), including those at both marked states."""
    r0, r1 = np.linalg.norm(np.stack((START, END))*weights, axis=1)
    if side*(r1-r0) <= 0:
        raise ValueError('Contour direction does not match the change in error.')
    # Include the two marked points in the mesh, not just on the analytic curve.
    angles = np.unique(np.r_[np.linspace(-np.pi/2, np.pi/2, 901),
                             np.arctan2(*(END*weights)[::-1]), 0.])
    unit = np.stack([np.cos(angles), np.sin(angles)]) / weights[:, None]
    np.testing.assert_allclose(np.sum((unit * weights[:, None])**2, axis=0),
                               1., rtol=1.e-13)
    for point, r in [(START, r0), (END, r1)]:
        assert np.min(np.linalg.norm(unit*r-point[:, None], axis=0)) < 1.e-12

    # Auxiliary levels lie on the low-stress and high-transfer sides of P*.
    left, right, lower, upper = FRAME
    outer = np.linalg.norm(weights*[right, max(abs(lower), abs(upper))])
    extent = (r1-left) if side < 0 else (outer-r1)
    # Nest translucent strips against the principal level. This avoids the
    # hairline seams that adjacent vector fills can leave in PDF viewers.
    offsets = np.geomspace(.12, extent/spacing, 56)[::-1]
    strips = [np.hstack((unit*r1, unit[:, ::-1]*(r1 + side*spacing*z))).T
              for z in offsets]
    colours = [(*mix(near, far, min(1., z/14)), .016*z*np.exp(-z/6.5))
               for z in offsets]
    ax.add_collection(PolyCollection(strips, facecolors=colours, edgecolors='none', zorder=0))

    power = 1.32
    count = int((extent / spacing)**(1 / power))
    for i in range(1, count + 1):
        r = r1 + side*spacing*i**power
        strength = .96*np.exp(-i/11.)
        stroke(ax, unit*r, mix(core, far, min(1., i/12)),
               1.45 if i % 4 == 0 else 1.00, 1, strength)

    # The open point has one reference level in each metric.
    stroke(ax, unit*r0, core, 1.8, 2, .53)
    return unit*r1


def vector(ax, start, stop, colour, width, head):
    arrow = ax.annotate('', xy=stop, xytext=start, zorder=11,
        arrowprops=dict(arrowstyle='-|>', color=colour, lw=width*SCALE,
                        mutation_scale=head*SCALE, shrinkA=0, shrinkB=0))
    arrow.arrow_patch.set_path_effects(
        [pe.Stroke(linewidth=(width+3.6)*SCALE, foreground=BACKGROUND), pe.Normal()])


def diagram():
    fig = plt.figure(figsize=SIZE, facecolor=BACKGROUND)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=FRAME[:2], ylim=FRAME[2:], aspect='equal')
    ax.set_axis_off()

    circle = family(ax, np.ones(2), STRESS, '#009fde', '#1043c6', .230, -1)
    ellipse = family(ax, TANGENT, TRANSFER, '#ff831e', '#d62f1c', .414, 1)
    for curve, colour in [(circle, STRESS), (ellipse, TRANSFER)]:
        for width, alpha in [(14., .12), (7., .30), (3.3, 1.)]:
            stroke(ax, curve, colour, width, 3, alpha)

    d = END - START
    gradients = np.stack([END, END*TANGENT**2])
    np.testing.assert_allclose([START @ START, (START*TANGENT) @ (START*TANGENT)],
                               [100., 100.])
    np.testing.assert_allclose(gradients @ d, [0., 72.], atol=1.e-13)
    np.testing.assert_allclose(gradients @ END / 2., [45., 81.])
    steps = (np.array(FRAME[2:]) - START[1])/TANGENT[1]
    path = START + steps[:, None]*TANGENT
    stroke(ax, path.T, BACKGROUND, 6.5, 6)
    stroke(ax, path.T, INK, 2.45, 7, .93)
    u = END / np.linalg.norm(END)
    v = -d / np.linalg.norm(d)
    corner = END - RIGHT_ANGLE_SIZE*u
    ax.plot([corner[0], 0], [corner[1], 0], color=INK, lw=1.85*SCALE,
            zorder=5, ls=(0, (3., 3.4)),
            path_effects=[pe.Stroke(linewidth=3.25*SCALE, foreground=BACKGROUND), pe.Normal()])
    vector(ax, START, START+.56*d, INK, 4.3, 32.)
    # Equal arrow lengths encode direction only. The two gradients have different norms.
    for normal, colour in zip(gradients, [STRESS, TRANSFER]):
        tip = END + ARROW_LENGTH*normal/np.linalg.norm(normal)
        vector(ax, END, tip, colour, 6.05, 39.)
    square = END + RIGHT_ANGLE_SIZE*np.array([[0., 0.], -u, v-u, v])
    ax.plot(*square.T, color=INK, lw=2.75*SCALE, zorder=13,
            path_effects=[pe.Stroke(linewidth=5.*SCALE, foreground=BACKGROUND), pe.Normal()])
    for point, face, edge, size in [(START, BACKGROUND, INK, 18.),
                                    (END, INK, BACKGROUND, 23.)]:
        ax.plot(*point, marker='o', ms=size*SCALE, mfc=face, mec=edge,
                mew=3.6*SCALE, zorder=15)
    fig.canvas.draw()
    axes = ax.transData.transform(np.eye(2)) - ax.transData.transform([0., 0.])
    np.testing.assert_allclose(axes, axes[0, 0]*np.eye(2), atol=1.e-10)
    np.testing.assert_allclose(ax.get_position().bounds, (0., 0., 1., 1.), atol=1.e-12)
    return fig


def save_cover(dest):
    fig = diagram()
    # The crop is part of the construction; keep the canvas at exactly 6:5.
    opts = dict(facecolor=BACKGROUND, bbox_inches=None, pad_inches=0)
    fig.savefig(dest/'FigGraphicalAbstract.jpg', dpi=300,
                pil_kwargs={'quality': 97, 'subsampling': 0}, **opts)
    fig.savefig(dest/'FigGraphicalAbstract.pdf', metadata={'CreationDate': None, 'ModDate': None,
                'Title': PAPER, 'Author': 'Shanghong Wang and Xu Zhang'}, **opts)
    plt.close(fig)


def main():
    setup()
    FIGURES.mkdir(exist_ok=True)
    save_cover(FIGURES)


if __name__ == '__main__':
    main()
