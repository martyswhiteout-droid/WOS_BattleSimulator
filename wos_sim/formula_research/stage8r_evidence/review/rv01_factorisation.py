"""rv01: how robust is the design's L5 claim ("with the +10 % counter passive the
six measured K cells factorise to <= 2.2 %")?

The claim rests on two 2-cell checks (one per non-Infantry dealer).  Each check uses
one counter cell and one non-counter cell, so the passive moves exactly one of the
two estimates by 10 %.  Re-run the check with the alternative values the design
itself reports for the uncertain cells:
  Lan->MM : frozen 488.71 (ENIF3 R08, one row)  vs corpus median 516.32 (probe04 a)
  MM->Inf : frozen 90.11                         vs corpus-derived 91.159
  Lan->Inf: 90.38 (Gatot-budget gate, model-conditional on LINEAR pooling at N=40/41)
            vs 111.29 (T3 'ordinary' edge, +23 %)
Then the Lan->Lan / MM->Lan cells the reading predicts (probe08) under each choice.
Pure arithmetic; read-only.
"""
import itertools
import math

KII, KIL, KIM = 12.524, 22.43, 73.16
KMM = 566.66
OPTS = {
    "Lan->MM": (488.71, 516.32),
    "MM->Inf": (90.11, 91.159),
    "Lan->Inf": (90.38, 111.29),
}


def check(lm, mi, li):
    out = {}
    for pas in (1.0, 1.10):
        g = {"Inf": KII, "Lan": KIL * pas, "MM": KIM}
        f_lan = (lm * pas / g["MM"], li / g["Inf"])
        f_mm = (mi * pas / g["Inf"], KMM / g["MM"])
        sp = lambda a: (max(a) / min(a) - 1) * 100
        fl, fm = math.sqrt(f_lan[0] * f_lan[1]), math.sqrt(f_mm[0] * f_mm[1])
        out[pas] = (sp(f_lan), sp(f_mm), fl * g["Lan"], fm * g["Lan"])
    return out


print(f"{'Lan->MM':>8} {'MM->Inf':>8} {'Lan->Inf':>8} | {'spread Lan':>18} | {'spread MM':>18} | Lan->Lan / MM->Lan (passive)")
for lm, mi, li in itertools.product(*OPTS.values()):
    o = check(lm, mi, li)
    print(f"{lm:8.2f} {mi:8.2f} {li:8.2f} | no {o[1.0][0]:5.1f}% pas {o[1.1][0]:5.1f}% | "
          f"no {o[1.0][1]:5.1f}% pas {o[1.1][1]:5.1f}% | {o[1.1][2]:6.1f} / {o[1.1][3]:6.1f}"
          f"   (no-passive {o[1.0][2]:6.1f} / {o[1.0][3]:6.1f})")

# what the two NanoMart Lancer mirrors need: band [30,32] turns; design's probe08 says
# 149.83 -> -14.3 %/-19.1 %, 179.67 -> +2.7 %/-3.0 %  => the rows want K(Lan->Lan) ~ 175-185
print("\nNanoMart Lan mirrors (band 30-32) are satisfied by K(Lan->Lan) ~ 175-185 (scaled from probe08).")
print("Third Lan->Lan row Alpaca_..._Gordon: +18.7 % at 149.83 -> +42.3 % at 179.67 (wants ~126,"
      " = the stage5 corpus-derived Lan->Lan 126.22, probe04 a).")
