"""DIAGNOSTIC arithmetic (no fit, no engine): marginal factor of each Lancer-captain row beside Seigel + Aisling, using
only the composition rules of record (GAME_RULES 6t/6u/6v, register rows 1-4, 9, 15, 22).  Base piles:
captains only (Seigel + Aisling) and with the observed 182 four (Ligeia, Nora, Elif, Jessie)."""

def base(four):
    b = dict(dd_IM=0.20, dd_L=0.20,             # Aisling S1
             dt_I_n=0.25, dt_I_s=0.30, dt_M=0.0, dt_L=0.0,   # Seigel S3
             eatk_LM=0.35, eatk_I=0.0,            # Seigel S2 on the enemy
             atk=0.0, deff=0.0, leth=0.0, edef=0.0)
    if four:
        b["dd_IM"] += 0.25 + 0.15   # Jessie + Nora (I+M)
        b["dd_L"] += 0.25           # Jessie
        b["dt_I_n"] += 0.15; b["dt_I_s"] += 0.15; b["dt_M"] += 0.15   # Nora
        b["eatk_LM"] += 0.25; b["eatk_I"] += 0.25                    # Elif
        b["edef"] += 0.25                                            # Ligeia
    return b

def add(pile, x):          # increase in an additive pile
    return (1 + pile + x) / (1 + pile)

def cut(pile, x):          # a cut that pools in a divisor: the protected side's gain
    return (1 + pile + x) / (1 + pile)

SP_RALLY = 0.30            # specials pool: items 20 + pets 10 (SPECIAL_BONUSES rows)
SP_GARR = 0.40             # + territory 10 on Attack / Defense in a garrison (fmodel.special; ASSUMED)

def flora_s3_mm_cut():
    """mean enemy-Marksman damage factor with Flora S3 (2 turns every 4, first fire 4) beside Aisling S2 (1 turn every
    3, first fire 3), pooled divisor; ratio of the without-Flora mean to the with-Flora mean over 120 turns."""
    w, wo = 0.0, 0.0
    for t in range(1, 121):
        a = 0.30 if t >= 3 and t % 3 == 0 else 0.0
        f = 0.30 if t >= 4 and (t % 4 in (0, 1)) else 0.0
        w += 1 / (1 + a + f)
        wo += 1 / (1 + a)
    return wo / w

for four in (False, True):
    b = base(four)
    print("=== base", "with the 182 four (Ligeia, Nora, Elif, Jessie)" if four else "captains only (Seigel + Aisling)")
    rows = {
        "Karol S1 own DT -20 all: Infantry toughness (normal hits)": cut(b["dt_I_n"], 0.20),
        "Karol S1: Marksman toughness": cut(b["dt_M"], 0.20),
        "Karol S1: Lancer toughness": cut(b["dt_L"], 0.20),
        "Karol S2 vs enemy Infantry, lab pile reading (MM dealer)": add(b["dd_IM"], 0.25),
        "Karol S2 vs enemy Infantry, catalog own-factor reading": 1.25,
        "Karol S2 vs enemy Lancers, lab pile reading": add(b["dd_IM"], 0.30),
        "Karol S3 Attack +15": add(b["atk"], 0.15),
        "Karol S3 Defense +10": add(b["deff"], 0.10),
        "Karol widget rally Attack +15": add(SP_RALLY, 0.15),
        "Estrella S1 enemy Defense -25 (divisor)": cut(b["edef"], 0.25),
        "Estrella S2 Attack +15": add(b["atk"], 0.15),
        "Estrella S3 Infantry DT -25: Infantry toughness": cut(b["dt_I_n"], 0.25),
        "Estrella S3 Lancer DD +25 (Lancers only)": add(b["dd_L"], 0.25),
        "Estrella widget garrison Attack +15": add(SP_GARR, 0.15),
        "Ursar S1 enemy Attack -25: toughness vs enemy L/M hits": cut(b["eatk_LM"], 0.25),
        "Ursar S1: toughness vs enemy Infantry hits": cut(b["eatk_I"], 0.25),
        "Ursar S2 Marksman (and Lancer) Lethality +30": add(b["leth"], 0.30),
        "Ursar S2 enemy Defense -30 on its turn (1 in 2)": cut(b["edef"], 0.30),
        "Ursar S2 enemy Defense -30, mean per turn (duty 0.5)": 0.5 * cut(b["edef"], 0.30) + 0.5,
        "Ursar widget rally Attack +15": add(SP_RALLY, 0.15),
        "Dominic S1 DD +20 all": add(b["dd_IM"], 0.20),
        "Dominic S1 + S3 DD on Infantry and Marksmen": add(b["dd_IM"], 0.35),
        "Dominic S3 I+M DT -15: Infantry toughness": cut(b["dt_I_n"], 0.15),
        "Dominic S3: Marksman toughness": cut(b["dt_M"], 0.15),
        "Dominic S2 Lancer DD +60 (Lancers only, lab pile reading)": add(b["dd_L"], 0.60),
        "Dominic widget rally Lethality +15": add(SP_RALLY, 0.15),
        "Flora S1 target curse, face expected value": 1 + 0.5 * 0.5,
        "Flora S2 Infantry DT -25 (normal hits): Infantry toughness": cut(b["dt_I_n"], 0.25),
        "Flora S3 enemy Infantry DT +30, mean per turn (2 in 4)": 1 + 0.5 * 0.30,
        "Flora S3 enemy Marksman DD -30 beside Aisling S2: toughness vs enemy MM (mean)": flora_s3_mm_cut(),
        "Flora widget garrison Health +15": add(SP_RALLY, 0.15),
    }
    for k, v in rows.items():
        print(f"  {k:85s} x{v:.3f}  ({(v - 1) * 100:+.1f} percent)")
