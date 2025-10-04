import random
import matplotlib.pyplot as plt

def barnsley_fern(n_points=200_000, skip=20, seed=None):
    """
    Draw the classic Barnsley fern using an Iterated Function System (IFS).

    Args:
        n_points (int): number of iterations (points) to plot.
        skip (int): throw away the first `skip` transient points.
        seed (int|None): random seed for reproducibility.
    """
    if seed is not None:
        random.seed(seed)

    # Affine transforms (a, b, c, d, e, f) with probabilities p
    transforms = [
        # Stem
        ((0.00, 0.00, 0.00, 0.16, 0.00, 0.00), 0.01),
        # Successively smaller leaflets
        ((0.85, 0.04, -0.04, 0.85, 0.00, 1.60), 0.85),
        ((0.20, -0.26, 0.23, 0.22, 0.00, 1.60), 0.07),
        ((-0.15, 0.28, 0.26, 0.24, 0.00, 0.44), 0.07),
    ]

    # Precompute cumulative probabilities
    cumprob = []
    acc = 0.0
    for _, p in transforms:
        acc += p
        cumprob.append(acc)

    xs, ys = [], []
    x, y = 0.0, 0.0
    for i in range(n_points + skip):
        # choose transform
        r = random.random()
        for (a,b,c,d,e,f), cp in zip((t[0] for t in transforms), cumprob):
            if r <= cp:
                x, y = a*x + b*y + e, c*x + d*y + f
                break
        if i >= skip:
            xs.append(x)
            ys.append(y)

    # plot
    plt.figure(figsize=(6, 9), dpi=120)
    plt.scatter(xs, ys, s=0.2, marker=".", linewidths=0)
    plt.axis("off")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    barnsley_fern()
