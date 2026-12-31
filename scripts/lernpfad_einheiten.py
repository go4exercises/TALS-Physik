r"""Grössen mit Einheit für den Selbsttest der Lernpfade: Zahl und Dimension (kg, m, s, K, A). Gelesen von verify_lernpfade.py und von den
Rechenhilfen (HILFEN) der Datendateien. EINHEIT enthält, was in \text{…} stehen darf; EINHEITEN dieselben als Namen für pruefung und werte
(dort heisst das Gramm gramm, weil g die Fallbeschleunigung ist, und der Liter liter)."""
import math


class Unlesbar(Exception):
    pass


class Einheit(Exception):
    pass


class Q:
    def __init__(self, v, d=()):
        self.v, self.d = float(v), (tuple(d) + (0,) * 5)[:5]

    @staticmethod
    def von(x):
        return x if isinstance(x, Q) else Q(x)

    def _gleich(self, o, was):
        o = Q.von(o)
        if self.d != o.d and 0 not in (self.v, o.v):             # 0 darf ohne Einheit stehen
            raise Einheit(f'{was}: {self} und {o} haben verschiedene Einheiten')
        return o, self.d if self.v else o.d

    def __add__(self, o):
        o, d = self._gleich(o, 'Summe')
        return Q(self.v + o.v, d)

    def __sub__(self, o):
        o, d = self._gleich(o, 'Differenz')
        return Q(self.v - o.v, d)

    def __mul__(self, o):
        o = Q.von(o)
        return Q(self.v * o.v, (a + b for a, b in zip(self.d, o.d)))

    def __truediv__(self, o):
        o = Q.von(o)
        return Q(self.v / o.v, (a - b for a, b in zip(self.d, o.d)))

    def __pow__(self, n):
        n = n.v if isinstance(n, Q) else n
        return Q(self.v ** n, (a * n for a in self.d))

    def __neg__(self):
        return Q(-self.v, self.d)

    def __radd__(self, o):
        return Q.von(o) + self

    def __rsub__(self, o):
        return Q.von(o) - self

    def __rtruediv__(self, o):
        return Q.von(o) / self

    def __lt__(self, o):
        return self.v < self._gleich(o, 'Vergleich')[0].v

    def __gt__(self, o):
        return self.v > self._gleich(o, 'Vergleich')[0].v

    __rmul__ = __mul__

    def __repr__(self):
        return f'{self.v:.6g} {self.d}'


kg, m, s, K, A = (Q(1, [int(i == j) for j in range(5)]) for i in range(5))
grad = math.pi / 180
N, h = kg * m / s ** 2, 3600 * s
g = 9.81 * m / s ** 2
J, Pa = N * m, N / m ** 2
W, C = J / s, A * s
V = W / A
EINHEIT = {
    'grad': Q(grad), 'proz': Q(0.01),
    'kg': kg, 'g': kg / 1000, 'mg': kg / 1e6, 't': 1000 * kg,
    'm': m, 'dm': m / 10, 'cm': m / 100, 'mm': m / 1000, 'µm': m / 1e6, 'nm': m / 1e9, 'km': 1000 * m,
    's': s, 'ms': s / 1000, 'µs': s / 1e6, 'min': 60 * s, 'h': h, 'd': 24 * h, 'Hz': 1 / s, 'kHz': 1000 / s, 'MHz': 1e6 / s, 'GHz': 1e9 / s, 'THz': 1e12 / s,
    'N': N, 'kN': 1000 * N, 'MN': 1e6 * N, 'Nm': N * m, 'kNm': 1000 * N * m, 'Ncm': N * m / 100,
    'J': J, 'kJ': 1e3 * J, 'MJ': 1e6 * J, 'GJ': 1e9 * J, 'Wh': W * h, 'kWh': 1e3 * W * h, 'MWh': 1e6 * W * h, 'GWh': 1e9 * W * h, 'TWh': 1e12 * W * h,
    'W': W, 'µW': W / 1e6, 'mW': W / 1000, 'kW': 1e3 * W, 'MW': 1e6 * W, 'GW': 1e9 * W,
    'Pa': Pa, 'hPa': 100 * Pa, 'kPa': 1e3 * Pa, 'MPa': 1e6 * Pa, 'mbar': 100 * Pa, 'bar': 1e5 * Pa,
    'l': m ** 3 / 1000, 'dl': m ** 3 / 1e4, 'ml': m ** 3 / 1e6, 'hl': m ** 3 / 10,
    'K': K, 'A': A, 'mA': A / 1000, 'µA': A / 1e6, 'V': V, 'mV': V / 1000, 'kV': 1000 * V, 'Ω': V / A, 'kΩ': 1000 * V / A, 'MΩ': 1e6 * V / A, 'C': C, 'mC': C / 1000, 'µC': C / 1e6, 'nC': C / 1e9, 'Ah': A * h, 'mAh': A * h / 1000,
    'CHF': Q(1), 'Rp': Q(0.01), 'rad': Q(1),
}
# min, l und g haben als Python-Namen schon eine Bedeutung oder sind leicht zu verwechseln
# In Python heissen Mikro und Ohm um, us, uA, … und ohm, kohm, Mohm
EINHEITEN = {{'min': 'minute', 'g': 'gramm', 'l': 'liter'}.get(k, k.replace('µ', 'u').replace('Ω', 'ohm')): v for k, v in EINHEIT.items() if k not in ('grad', 'proz')}
NULLPUNKT = 273.15                                                # 0 °C in Kelvin


def winkelfunktion(f, x):
    x = Q.von(x)
    if any(x.d):
        raise Einheit(f'{f.__name__}: {x} ist keine reine Zahl')
    return Q(f(x.v))


sin, cos, tan, arcsin, arctan, arccos = ((lambda x, f=f: winkelfunktion(f, x)) for f in (math.sin, math.cos, math.tan, math.asin, math.atan, math.acos))
