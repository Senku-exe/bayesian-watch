# bayesian-watch

[![CI](https://github.com/Senku-exe/bayesian-watch/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/bayesian-watch/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Online Welford statistics, EWMA/CUSUM drift alarms, and exact conjugate Bayesian change-point stream analyzer.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Single-pass Welford online mean and variance estimator (numerically stable).
- Two-sided CUSUM drift detector catching persistent mean shifts early.
- Exponentially Weighted Moving Average (EWMA) control limits (`L·σ`).
- Exact Beta-Binomial conjugate Bayesian posterior updater returning mean and credible spread.

## Quick Start

```bash
git clone https://github.com/Senku-exe/bayesian-watch.git
cd bayesian-watch
PYTHONPATH=src python -m bayesian_watch --help
```

### Example

```bash
PYTHONPATH=src python -m bayesian_watch analyze metrics.json
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
