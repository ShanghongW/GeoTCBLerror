"""Dimensionless analytical examples for Figure 1. No LES input is needed."""
from pathlib import Path

import numpy as np


def uniform_fits():
    """Two independent unpenalised stress projections at equal strain intensity."""
    D = np.diag([1., -1., 0.]) / np.sqrt(2.)
    F = np.array([[0., 1., 0.], [1., 0., 0.], [0., 0., 0.]]) / np.sqrt(2.)
    A = np.stack((D, D))
    target = np.stack((D+F, D+F))
    X, K = np.stack((D+2*F, -D)), np.stack((F, -F))
    basis = np.stack((A, X, K), axis=-1)
    projected = -np.einsum("pijn,pij->pn", basis, A)
    np.testing.assert_allclose(projected, [[-1, -1, 0], [-1, 1, 0]], atol=1e-14)
    fits = []
    for n in (2, 3):
        design = basis[..., :n].reshape(-1, n)
        coef, _, rank, _ = np.linalg.lstsq(design, target.ravel(), rcond=None)
        np.testing.assert_equal(rank, n)
        np.testing.assert_equal(np.linalg.matrix_rank(projected[:, :n]), 2)
        e = basis[..., :n] @ coef - target
        np.testing.assert_allclose(design.T @ e.ravel(), 0., atol=1e-13)
        h = np.sum(e*e, axis=(1, 2))
        q = np.einsum("pij,pij->p", e, A)**2  # A:A = 1 at both sites
        fits.append([*np.pad(coef, (0, 3-n)), h.mean(), q.mean(), (h-q).mean()])
    np.testing.assert_allclose(fits, [[1., 1/3, 0., 2/3, 1/9, 5/9],
                                     [1., 1/2, -1/2, 1/2, 1/4, 1/4]], atol=1e-13)
    return np.array(fits)



def uniform():
    fits = uniform_fits()
    np.testing.assert_allclose(fits[:, 1]**2, fits[:, 4], atol=1e-13)
    # At a=1 the ellipse through the constrained fit has equation
    # 2(b-1/2)^2+(b+c)^2=J_tau(P_2)-J_tau(P_3).
    theta = np.linspace(0., 2*np.pi, 801)
    radius = np.sqrt(fits[0, 3]-fits[1, 3])
    b = fits[1, 1] + radius*np.cos(theta)/np.sqrt(2.)
    c = radius*np.sin(theta)-b
    np.testing.assert_allclose(b*b+(b-1)**2+(b+c)**2, fits[0, 3], atol=1.e-13)
    return {
        "uniform_columns": np.array(["a", "b", "c", "J_tau", "J_Pi", "E_perp"]),
        "uniform_fits": fits,
        "uniform_contour": np.column_stack((b, c)),
    }


def nonuniform():
    # Orthogonal stress projection onto the line start + alpha * tangent.
    start = np.array([10., 0.])
    tangent = np.array([1., 3.])
    strain = np.array([1., 3.])
    end = start - tangent * (start @ tangent) / (tangent @ tangent)
    points = np.stack((start, end))
    weights = np.stack((np.ones(2), strain))
    # First index: stress, transfer. Second index: P_0, P_*.
    levels = np.empty((2, 2))
    t = np.linspace(0, 2*np.pi, 1201)
    circle = np.column_stack([np.cos(t), np.sin(t)])
    contours = np.empty((2, 2, len(t), 2))
    for i, w in enumerate(weights):
        for j, p in enumerate(points):
            levels[i, j] = np.mean((p*w)**2)
            xy = circle * np.linalg.norm(p*w)/w
            np.testing.assert_allclose(np.mean((xy*w)**2, axis=1), levels[i, j], rtol=1e-13)
            contours[i, j] = xy
    gradients = end * weights**2
    np.testing.assert_allclose(levels, [[50, 45], [50, 81]])
    np.testing.assert_allclose(gradients @ tangent, [0., -72.], atol=1e-13)
    return {
        "points": points, "tangent": tangent, "strain": strain,
        "line": start + np.array([-6., 6.])[:, None]*tangent,
        "levels": levels, "contours": contours, "gradients": gradients,
    }


def main():
    path = Path(__file__).resolve().parents[1] / "data" / "Fig1.npz"
    path.parent.mkdir(exist_ok=True)
    t = np.linspace(-.18, 1.75, 301)
    data = dict(local_error=np.array([.8, .6]),
                local_arc=np.column_stack((np.cos(t), np.sin(t))),
                **uniform(), **nonuniform())
    np.savez_compressed(path, **data)
    print(f"Wrote {path}")
    print("Equal strain: P2, P3 (J_tau, J_Pi)\n", data["uniform_fits"][:, 3:5])
    print("Unequal strain: P0, P* (J_tau, J_Pi)\n", data["levels"].T)


if __name__ == "__main__":
    main()
