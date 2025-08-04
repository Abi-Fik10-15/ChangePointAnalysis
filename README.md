# B5W10: Change Point Analysis - Interim Submission

## Overview
This project applies statistical change point analysis techniques to time series data to detect points where the underlying statistical properties change significantly. Methods include PELT, Binary Segmentation, and Bayesian approaches (placeholder).

## Repository Structure
See recommended layout:
- `data/raw/`: Original time series.
- `data/processed/`: Cleaned/prepared series.
- `src/`: Core modules.
- `notebooks/`: Exploratory analysis.
- `results/`: Output plots and metrics.
- `tests/`: Unit tests.

## Installation
```bash
git clone <repo-url>
cd B5W10-ChangePointAnalysis
pip install -r requirements.txt
```

## Usage Example
Generate synthetic data and run change point detection:
```bash
python src/change_point_detection.py --output results/plots/example_changepoint.png
```

## Reproducibility
- Seed fixed (`SEED=42`).
- Dependencies locked in `requirements.txt`.
- Tests verify core functionality.

## Testing
```bash
pytest tests/
```
"# ChangePointAnalysis" 
