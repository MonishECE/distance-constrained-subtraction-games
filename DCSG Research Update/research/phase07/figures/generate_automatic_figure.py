#!/usr/bin/env python3
"""Make one figure from the proved exact block-count formula."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def count(t: int) -> int:
    return (2 ** (t + 1) - 2) // 3 if t % 2 == 0 else (2 ** t + 1) // 3


def main() -> None:
    ts = list(range(0, 19))
    values = [count(t) / (2 ** t) for t in ts]
    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.plot(ts, values, marker='o', label='Exact fraction of nonempty rows')
    ax.axhline(1 / 3, linestyle='--', label='Odd-depth limit: 1/3')
    ax.axhline(2 / 3, linestyle=':', label='Even-depth limit: 2/3')
    ax.set_xticks(ts)
    ax.set_xlabel('Depth t of the binary block')
    ax.set_ylabel('Fraction of nonempty universal rows')
    ax.set_title('The universal row sequence has no natural density')
    ax.legend()
    ax.grid(True, alpha=0.3)
    fig.tight_layout()
    out = Path(__file__).resolve().parent / 'fig_07_automatic_block_density.png'
    fig.savefig(out, dpi=200)
    plt.close(fig)
    print(f'Created {out}')


if __name__ == '__main__':
    main()
