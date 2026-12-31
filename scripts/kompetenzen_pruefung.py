r"""Rechnungen zu den Prüfaufgaben der Kompetenzmatrix, gelesen von verify_kompetenzen.py.

Jeder Eintrag ist NUR aus dem Auftrag gebildet (Dateien kompetenzen_lg4.py bis _lg6.py, Feld stufen), nie aus der Lösung abgeschrieben.
p('4.1-1 S2', …): alle Werte, die der Auftrag verlangt, dazu die Zwischenwerte des Lösungswegs. Jeder Wert muss in der Lösung stehen,
und jede Zahl der Lösung muss im Auftrag stehen, hier gerechnet oder in `bekannt` aufgeführt sein (Naturwerte, Umrechnungen).
Einheiten wie in den Lernpfaden (lernpfad_einheiten.py): gramm, liter, minute, ohm.
"""
from math import pi

from lernpfad_einheiten import EINHEITEN, K, NULLPUNKT, Q, arcsin, arctan, cos, g, grad, sin, tan

globals().update({k: v for k, v in EINHEITEN.items() if k.isidentifier()})
RECHNUNG, BEKANNT = {}, {}
cW, Lf = 4182 * J / kg / K, 334 * kJ / kg
rhoW = 1000 * kg / m ** 3
c_licht = Q(3.0e8) * m / s                                        # gerundet, wie auf den Themenseiten


def p(wo, *werte, bekannt=()):
    assert wo not in RECHNUNG, wo
    RECHNUNG[wo], BEKANNT[wo] = [Q.von(w) for w in werte], [Q.von(w) for w in bekannt]


def runde(x, stellen):
    """«rund das 400-Fache»: auf so viele Ziffern gerundet."""
    return Q(float(f'{Q.von(x).v:.{stellen - 1}e}'))


def grd_c(x):
    """Temperatur in °C als absolute Temperatur."""
    return Q(x + NULLPUNKT) * K


def wurzel(x):
    return x ** 0.5


# dürfen in jeder Lösung stehen: Fallbeschleunigung, Wasser, Licht, Elementarladung, Fixpunkte, 273.15, 3.6 MJ/kWh, rechter Winkel
NATURWERTE = [Q.von(x) for x in (g, rhoW, cW, c_licht, Q(1.602e-19) * C, grd_c(0), grd_c(100), grd_c(-NULLPUNKT), Q(NULLPUNKT), Q(3.6), 3.6 * MJ / kWh, 0 * grad, 90 * grad, 0 * s, 60 * s)]


# ── 4.1 Kinematik ──
p('4.1-1 S2', 108 * km / h, 108 * km / h / (40 * s), 60 * km / (35 * minute))
p('4.1-1 S3', 2 / (1 / (20 * km / h) + 1 / (30 * km / h)), bekannt=[25 * km / h])
p('4.1-2 S1', 30 * m / s - 1.5 * m / s)
p('4.1-2 S2', wurzel((12 * m / s) ** 2 + (5 * m / s) ** 2), arctan(Q(5 / 12)), bekannt=[5 / 12])
p('4.1-2 S3', arcsin(Q(2.4 / 4)), wurzel((4 * m / s) ** 2 - (2.4 * m / s) ** 2), 80 * m / (3.2 * m / s), 80 * m / (4 * m / s), 20 * s * 2.4 * m / s)
p('4.1-3 S2', 72 * km / h, (72 * km / h) ** 2 / (2 * 5 * m / s ** 2), wurzel(2 * 20 * m / g), 8 * m / s * wurzel(2 * 20 * m / g))
_halt = 30 * km / h * 1 * s + (30 * km / h) ** 2 / (14 * m / s ** 2)
assert 50 * km / h * 1 * s > _halt                                # das zweite Auto ist dort noch in der Reaktionszeit, also ungebremst
p('4.1-3 S3', 30 * km / h, 50 * km / h, 30 * km / h * 1 * s, (30 * km / h) ** 2 / (14 * m / s ** 2), _halt, 50 * km / h * 1 * s)
_f = 1200 / (60 * s)
p('4.1-4 S2', _f, 2 * pi * _f, 2 * pi * _f * 0.25 * m, (2 * pi * _f) ** 2 * 0.25 * m, runde((2 * pi * _f) ** 2 * 0.25 * m / g, 1))
p('4.1-4 S3', wurzel(6 * m / s ** 2 * 60 * m), wurzel(Q(2)), wurzel(6 * m / s ** 2 * 120 * m))

# ── 4.2 Dynamik ──
p('4.2-1 S2', 100 * km / h, 100 * km / h / (8 * s), 1400 * kg * 100 * km / h / (8 * s))
p('4.2-1 S3', 10 * s * 30 / 12, bekannt=[50 * km / h])
p('4.2-2 S2', (80 * N - 24 * N) / (35 * kg), 36 * km / h, 1200 * kg * (10 * m / s) ** 2 / (40 * m))
p('4.2-2 S3', wurzel(0.4 * g * 50 * m))

# ── 4.3 Energie ──
p('4.3-2 S2', 60 * N * cos(35 * grad) * 50 * m)
_FG = 40 * kg * g
p('4.3-2 S3', _FG, _FG * 1.2 * m, _FG * 1.2 / 3, _FG * 1.2 / 3 + 45 * N, (_FG * 1.2 / 3 + 45 * N) * 3 * m)
p('4.3-3 S2', wurzel(2 * g * 1.2 * m))
p('4.3-3 S3', wurzel((8 * m / s) ** 2 + 2 * g * 12 * m))
_E0, _E1 = 65 * kg * g * 20 * m, 0.5 * 65 * kg * (14 * m / s) ** 2
p('4.3-4 S2', _E0, _E1, _E0 - _E1, (_E0 - _E1) / (90 * m))
_dk, _dp = 0.5 * 95 * kg * ((7 * m / s) ** 2 - (5 * m / s) ** 2), 95 * kg * g * 30 * m
p('4.3-4 S3', _dk, _dp, 20 * N * 500 * m, _dk + _dp + 20 * N * 500 * m)
p('4.3-5 S1', bekannt=[Q(0.3)])
p('4.3-5 S3', (1 - 0.30) * 1361 * W / m ** 2 / 4, (1 - 0.29) * 1361 * W / m ** 2 / 4, 1361 * W / m ** 2 / 4 * 0.01, bekannt=[Q(4)])
_P = 250 * kg * g * 12 * m / (20 * s)
p('4.3-6 S2', _P, _P / (2 * kW))
p('4.3-6 S3', 500 * N * 100 * km, 50 * MJ / 0.85, 50 * MJ / 0.25, Q(0.85 / 0.25), 90 * km / h, 500 * N * 90 * km / h)

# ── 4.4 Statik ──
p('4.4-1 S2', 5 * cm, 250 * N * cos(40 * grad), 250 * N * sin(40 * grad), 50 * N / (1 * cm))
p('4.4-1 S3', 120 * N * cos(35 * grad), 120 * N * sin(35 * grad), 2 * 120 * N * sin(35 * grad))
p('4.4-2 S2', 180 * N * 0.3 * m, 180 * N * 0.3 * m * sin(60 * grad))
p('4.4-2 S3', 300 * N * 17 * cm, 300 * N * 17 / 9, 300 * N * 17 / 9 * 4 * cm, 300 * N * 17 / 9 * 4 / 34)
p('4.4-3 S2', 80 * kg * g, 0.5 * 80 * kg * g, 250 * N)
p('4.4-3 S3', 0.06 * kg * g, 0.06 * kg * g / 0.3)
p('4.4-4 S1', 10 * N, 70 * N, 50 * N)
_x, _y = 60 * N - 20 * N + 45 * N * cos(50 * grad), 45 * N * sin(50 * grad)
p('4.4-4 S2', _x, _y, wurzel(_x ** 2 + _y ** 2), arctan(_y / _x), bekannt=[_y / _x])
p('4.4-4 S3', 8 * kg * g, 8 * kg * g / (2 * sin(10 * grad)))
_B = (200 * N * 2 * m + 600 * N * 1 * m) / (4 * m)
p('4.4-5 S2', 200 * N * 2 * m + 600 * N * 1 * m, 4 * m / 2, _B, 800 * N - _B, tan(20 * grad))
p('4.4-5 S3', 0.4 * m / 2, 0.8 * m / 2, arctan(Q(0.4 / 0.8)), arctan(Q(0.6)))

# ── 4.5 Hydrostatik ──
p('4.5-1 S2', 2.4 * bar, bekannt=[1e4 * cm ** 2, 2.4e5 * N])
p('4.5-1 S3', 1400 * kg * g / 4, 1400 * kg * g / 4 / (2.4 * bar))
p('4.5-2 S2', 20 * N / (0.8 * cm ** 2), 20 * N / (0.01 * mm ** 2), Q(80 / 0.01))
p('4.5-2 S3', 36 * t * g / 4, 36 * t * g / 4 / (200 * kPa), wurzel(36 * t * g / 4 / (200 * kPa)), 67 * cm)                      # aufgerundet: 66 cm wären zu wenig
assert 66 * cm < wurzel(36 * t * g / 4 / (200 * kPa)) and wurzel(36 * t * g / 4 / (200 * kPa)) < 67 * cm
p('4.5-3 S2', rhoW * g * 15 * m, rhoW * g * 15 * m + 970 * hPa)
p('4.5-3 S3', 950 * hPa / (rhoW * g))
_p = 1200 * kg * g / (500 * cm ** 2)
p('4.5-4 S2', 1200 * kg * g, _p, _p * 4 * cm ** 2)
p('4.5-4 S3', 500 * cm ** 2, 1200 * kg * g, 500 * cm ** 2 * 1.6 * m / (4 * cm ** 2 * 20 * cm), 1000 * 20 * cm, Q(500 / 4), _p * 4 * cm ** 2, _p * 4 * cm ** 2 * 200 * m, 1200 * kg * g * 1.6 * m)
p('4.5-5 S2', 5.4 * kg * g, rhoW * 2 * liter * g, 5.4 * kg * g - rhoW * 2 * liter * g)
p('4.5-5 S3', 4 * m * 2 * m, 600 * kg / (rhoW * 8 * m ** 2), rhoW * 8 * m ** 2 * 0.3 * m, 2400 * kg - 600 * kg, Q(1800 / 75))

# ── 5.1 Temperatur ──
p('5.1-1 S2', bekannt=[grd_c(-10)])
p('5.1-2 S2', bekannt=[5800 * K, 273])
p('5.1-2 S3', 100 * K, 0.37 * bar / (100 * K), 1 * bar / (0.37 * bar / (100 * K)), bekannt=[0.01 * bar, grd_c(-270)])
p('5.1-3 S1', bekannt=[5 * K, grd_c(5)])
p('5.1-3 S2', grd_c(-18), grd_c(37), grd_c(77 - NULLPUNKT), grd_c(1200 - NULLPUNKT), (22 + 18) * K)
p('5.1-3 S3', grd_c(10), grd_c(20), grd_c(20) / grd_c(10), grd_c(20) / grd_c(10) - 1, 2 * grd_c(10))

# ── 5.2 Wärme ──
p('5.2-1 S1', bekannt=[grd_c(1000), grd_c(70)])
p('5.2-1 S2', bekannt=[grd_c(80), grd_c(20)])
p('5.2-1 S3', 10 * kJ / (0.5 * kg * cW), 10 * kJ / (0.5 * kg * 450 * J / kg / K))
_Q = 1 * kg * cW * (100 - 15) * K
p('5.2-2 S2', grd_c((0.2 * 90 + 0.05 * 5) / 0.25), 1 * kg, (100 - 15) * K, _Q / (0.85 * 2000 * W))
_Q = 0.3 * kg * cW * (25 - 5) * K
_Eis = _Q / (Lf + cW * 5 * K)
p('5.2-2 S3', _Q, (25 - 5) * K, 5 * K, Lf + cW * 5 * K, _Eis, _Q / (cW * 5 * K))
_a, _b, _c = 0.5 * kg * 2100 * J / kg / K * 20 * K, 0.5 * kg * Lf, 0.5 * kg * cW * 100 * K
p('5.2-3 S1', bekannt=[grd_c(-10), grd_c(110)])
p('5.2-3 S2', 20 * K, 100 * K, _b / (500 * W), _c / (500 * W), _a / (500 * W), (_a + _b) / (500 * W), (_a + _b + _c) / (500 * W))
p('5.2-3 S3', 6000 * J / (0.2 * kg * 40 * K), 6000 * J / (0.2 * kg * 20 * K), 15 * kJ / (0.2 * kg), 30 * kJ / (0.2 * kg))
p('5.2-4 S1', 42.6 * MJ, 0.9 * 42.6 * MJ, 1 - Q(0.9))
p('5.2-4 S2', 0.85 * 12 * kg * 17 * MJ / kg)
_Q = 200 * kg * cW * (60 - 10) * K
p('5.2-4 S3', 200 * kg, (60 - 10) * K, _Q, _Q / (0.9 * 42.6 * MJ / kg), _Q / (0.9 * 42.6 * MJ / kg) / (0.84 * kg / liter), _Q / 3.5)
p('5.2-5 S2', 40 * 0.2 * 1100 * kWh, 0.3 * 8800 * kWh, 0.55 * 4500 * kWh, 1100 * kWh / m ** 2)
p('5.2-5 S3', 55 * kWh, 95 * kWh, 58 * 3.5 * kWh, 35 * 3.5 * kWh + 55 * kWh)

p('5.2-6 S3', bekannt=[grd_c(25)])
p('5.2-7 S2', (15 + 18) * K)

# ── 5.3 Wärmeausdehnung ──
p('5.3-1 S2', (60 + 10) * K, 3 * m * 23.8e-6 / K * 70 * K, 50 * liter * 1.1e-3 / K * 20 * K)
p('5.3-1 S3', 700 * m * 0.21e-3 / K * 1 * K)
p('5.3-2 S2', grd_c(15), grd_c(55), 8 * bar * grd_c(55) / grd_c(15), 8 * bar * 55 / 15)
p('5.3-2 S3', grd_c(15), grd_c(-50), 3 * m ** 3 * 950 / 265 * grd_c(-50) / grd_c(15), Q(950 / 265), grd_c(-50) / grd_c(15), bekannt=[10 * km])

# ── 6.1 Wellen ──
p('6.1-1 S2', 12 / (60 * s), 5 * s, 8 * m / (5 * s))
p('6.1-1 S3', 340 * m / s / (440 * Hz), 1500 * m / s / (440 * Hz))
p('6.1-2 S2', 340 * m / s * 6 * s)
p('6.1-2 S3', 20 * s / (1 / (3.5 * km / s) - 1 / (6 * km / s)))
p('6.1-4 S2', c_licht / (100 * MHz), c_licht / (532 * nm), c_licht / (532 * nm) / (100 * MHz) / 1e6)
p('6.1-5 S1', bekannt=[0.5 * um, 10 * um])
p('6.1-5 S2', c_licht / (0.5 * um), c_licht / (10 * um), Q(10 / 0.5))
p('6.1-5 S3', bekannt=[Q(99) / 100, Q(0.04) / 100])

# ── 6.2 Elektrizität ──
p('6.2-1 S2', 3.2 * nC / (Q(1.602e-19) * C), 3.2 * nC / (Q(1.602e-19) * C) / 1e9)
p('6.2-2 S2', 1800 * W / (230 * V), 1800 * W / (230 * V) * 600 * s, 1.8 * kW * 10 * minute, 0.3 * 25 * Rp, bekannt=[25 * Rp / kWh, 6, 10 * minute])
p('6.2-2 S3', 60 * kWh / (2.3 * kW), 60 * kWh / (11 * kW), 60 * kWh / (150 * kW), 150 * kW / (400 * V), 2 * 400 * V)
_R = 0.017 * ohm * mm ** 2 / m * 50 * m / (1.5 * mm ** 2)
_R2 = 0.017 * ohm * mm ** 2 / m * 50 * m / (2.5 * mm ** 2)
p('6.2-3 S1', bekannt=[4])
p('6.2-3 S2', 2 * 25 * m, _R)
p('6.2-3 S3', 2 * 25 * m, 0.017 * ohm * mm ** 2 / m, _R, _R * 10 * A, _R * (10 * A) ** 2, _R2, _R2 * (10 * A) ** 2, 1 - _R2 / _R)
_I = 12 * V / (250 * ohm)
p('6.2-4 S2', 250 * ohm, _I, _I * 100 * ohm, _I * 150 * ohm, 60 * ohm, 12 * V / (60 * ohm), 12 * V / (100 * ohm), 12 * V / (150 * ohm))
p('6.2-4 S3', 20 * ohm, 40 * ohm, 0.3 * A, 6 * V, 6 * V / (60 * ohm), 6 * V / (30 * ohm), 12 * V / (80 * ohm), bekannt=[1 / (60 * ohm) + 1 / (30 * ohm)])
p('6.2-5 S2', 230 * V / (2.3 * kohm), bekannt=[10 * mA, 40 * mA, 30 * mA])
p('6.2-5 S3', 230 * V / (0.5 * ohm), 230 * V)
