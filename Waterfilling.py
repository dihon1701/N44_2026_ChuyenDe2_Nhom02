# Doc input.txt:  dong 1 "L P", dong 2 "lam_1 ... lam_L".
# Ghi output.txt: dong 1 C (6 chu so thap phan), dong 2 x_1 ... x_L.
# Chay: python3 waterfill.py [input.txt] [output.txt]

import sys
import numpy as np

def waterfill(lam, P):
    L = lam.size
    b = 1.0 / lam                      # "do cao nen" cua tung kenh
    bs = np.sort(b)                    # sap xep tang dan
    # F[k-1] = luong nuoc can de muc nuoc vua cham day kenh thu k (khong giam)
    F = np.concatenate(([0.0], np.cumsum(np.arange(1, L) * np.diff(bs))))
    k = max(int(np.searchsorted(F, P, side="left")), 1)   # so kenh hoat dong k*
    mu = bs[k - 1] + (P - F[k - 1]) / k                   # muc nuoc mu*
    x = np.maximum(mu - b, 0.0)                           # cong suat moi kenh
    return x, float(np.sum(np.log1p(lam * x)))            # C chi de bao cao


def main():
    inp = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    out = sys.argv[2] if len(sys.argv) > 2 else "output.txt"
    with open(inp) as f:
        tok = f.read().split()
    L, P = int(tok[0]), float(tok[1])
    lam = np.array(tok[2:2 + L], dtype=np.float64)
    x, C = waterfill(lam, P)
    with open(out, "w") as f:
        f.write(f"{C:.6f}\n" + " ".join(f"{v:.10g}" for v in x) + "\n")


if __name__ == "__main__":
    main()