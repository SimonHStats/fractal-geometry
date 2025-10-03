import matplotlib.pyplot as plt

def refine_middle_third(intervals):
    """Given [(a,b)], remove the open middle third of each interval."""
    out = []
    for a, b in intervals:
        L = b - a
        out.append((a, a + L/3))       # left third
        out.append((b - L/3, b))       # right third
    return out

def cantor_iterations(n):
    """
    Build E_0..E_n for the standard Cantor middle-third construction.
    Returns a list [E_0, E_1, ..., E_n], where each E_k is a list of (a, b) tuples.
    """
    levels = [[(0.0, 1.0)]]  # E_0
    for _ in range(n):
        levels.append(refine_middle_third(levels[-1]))
    return levels

def plot_cantor(levels, line_width=8):
    """
    Plot the list of levels produced by cantor_iterations.
    E_0 at the top, E_n at the bottom, labeled on the y-axis.
    """
    n = len(levels) - 1
    fig, ax = plt.subplots(figsize=(10, 0.9*(n+1)))

    for i, E in enumerate(levels):
        y = n - i  # top to bottom
        for a, b in E:
            ax.plot([a, b], [y, y], linewidth=line_width, solid_capstyle='butt', color='black')

    ax.set_xlim(0, 1)
    ax.set_ylim(-0.5, n + 0.5)
    ax.set_yticks([n - i for i in range(n + 1)])
    ax.set_yticklabels([f"E_{i}" for i in range(n + 1)])
    ax.set_xticks([0, 1/3, 2/3, 1])
    ax.set_xticklabels(["0", "1/3", "2/3", "1"])


    # Minimalist styling
    ax.grid(False)
    for spine in ["top", "right", "left", "bottom"]:
        ax.spines[spine].set_visible(False)

    plt.tight_layout()
    plt.show()

# ---- Run it: change N to see more/less iterations ----
N = 5  # E_0 through E_5 (a few iterations)
levels = cantor_iterations(N)
plot_cantor(levels)

# If you also want to inspect the intervals numerically:
for i, E in enumerate(levels):
    print(f"E_{i} ({len(E)} intervals, each length {3**(-i):.6f}):")
    print(E)
