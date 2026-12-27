from __future__ import annotations

import math
from typing import List

class WelfordStats:
    def __init__(self) -> None:
        self.n = 0
        self.mean = 0.0
        self.m2 = 0.0

    def update(self, x: float) -> None:
        self.n += 1
        delta = x - self.mean
        self.mean += delta / self.n
        self.m2 += delta * (x - self.mean)

    @property
    def variance(self) -> float:
        return self.m2 / (self.n - 1) if self.n > 1 else 0.0

    @property
    def std(self) -> float:
        return math.sqrt(max(0.0, self.variance))

def detect_cusum_shifts(values: List[float], warmup: int = 8, k: float = 0.5, h: float = 4.0) -> dict:
    if len(values) <= warmup:
        return {"alarms": [], "baseline_mean": 0.0, "baseline_std": 0.0}
    w = WelfordStats()
    for x in values[:warmup]:
        w.update(x)
    mu = w.mean
    sd = max(w.std, 1e-6)
    s_pos = s_neg = 0.0
    alarms = []
    for i in range(warmup, len(values)):
        z = (values[i] - mu) / sd
        s_pos = max(0.0, s_pos + z - k)
        s_neg = max(0.0, s_neg - z - k)
        if s_pos > h or s_neg > h:
            alarms.append({"index": i, "value": values[i], "direction": "UP" if s_pos > h else "DOWN", "stat": round(max(s_pos, s_neg), 3)})
            s_pos = s_neg = 0.0
    return {"baseline_mean": round(mu, 4), "baseline_std": round(sd, 4), "alarms": alarms}

def ewma_series(values: List[float], alpha: float = 0.3) -> List[float]:
    if not values:
        return []
    out = [values[0]]
    for x in values[1:]:
        out.append(alpha * x + (1.0 - alpha) * out[-1])
    return out

def beta_binomial_update(alpha0: float, beta0: float, successes: int, trials: int) -> dict:
    a = alpha0 + successes
    b = beta0 + (trials - successes)
    mean = a / (a + b)
    var = (a * b) / (((a + b) ** 2) * (a + b + 1.0))
    return {"alpha": a, "beta": b, "posterior_mean": round(mean, 5), "posterior_std": round(math.sqrt(var), 5)}
