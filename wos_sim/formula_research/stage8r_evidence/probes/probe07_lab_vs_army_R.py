"""probe07: does the LAB per-unit law predict the army-scale class-pair constants?

For a one-class-per-side army battle with per-unit clocks t(a->d) and t(d->a),
beta/alpha = t(a->d)/t(d->a).  Write it as S_panel * R where S_panel is the
panel-only ratio (probe03) and R the class-pair part.  The lab law (passive-
corrected factorisation, probe04 d; same tier both sides so m(tier) cancels)
predicts
    R_lab(a,d) = [Tough(d)/Off(a)/1.1^[a counters d]] / [Tough(a)/Off(d)/1.1^[d counters a]]
Compare with the R each army battle implies under p=1 and p=1/2 (probe03).
Read-only.
"""
import importlib.util
import os

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("p3", os.path.join(HERE, "probe03_pooling.py"))
p3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p3)

TOUGH = {"Infantry": 300.58, "Lancer": 98.69, "Marksman": 73.16}
OFF = {"Infantry": 1.000, "Lancer": 2.747, "Marksman": 3.832}
COUNTER = {("Infantry", "Lancer"), ("Lancer", "Marksman"), ("Marksman", "Infantry")}


def t_unit(d, t):
    return TOUGH[t] / OFF[d] / (1.10 if (d, t) in COUNTER else 1.0)


def main():
    import io
    import contextlib
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        out = p3.part2()
    pairs = {"exp1": ("Infantry", "Infantry"), "exp2": ("Infantry", "Infantry"),
             "exp7": ("Infantry", "Infantry"), "exp4": ("Infantry", "Lancer"),
             "exp4b": ("Infantry", "Lancer"), "exp5": ("Infantry", "Marksman"),
             "X2": ("Infantry", "Marksman"), "exp3a": ("Lancer", "Marksman"),
             "X1": ("Lancer", "Marksman")}
    print(f"{'battle':6} {'pair':16} {'R_lab':>7} | {'R p=1':>7} {'dev':>7} | {'R p=1/2':>7} {'dev':>7}")
    for k, (a, d) in pairs.items():
        S, f, R1, R5 = out[k]
        rl = t_unit(a, d) / t_unit(d, a)
        print(f"{k:6} {a[:3]+'->'+d[:3]:16} {rl:7.4f} | {R1:7.4f} {100*(R1/rl-1):+6.1f}% | {R5:7.4f} {100*(R5/rl-1):+6.1f}%")


if __name__ == "__main__":
    main()
