# Seoul Bike Rental Demand Prediction

A Poisson generalized additive model (GAM) predicts hourly bike rentals in Seoul from calendar and weather variables. It achieved **MAE 138.81 rentals/hour**, **66.3% below** the training-hour-average baseline on 1,270 randomly held-out hours.

## Results

| Model | Test MAE ↓ | Test RMSE ↓ | Test R² ↑ |
| --- | ---: | ---: | ---: |
| Hourly-average baseline | 412.07 | 530.34 | 0.332 |
| Poisson GAM | **138.81** | **221.82** | **0.883** |

MAE and RMSE are measured in rentals per hour. Both models were evaluated on the same records. The table and figure come from the saved outputs in [`Gam_poisson.ipynb`](Gam_poisson.ipynb).

![Two scatterplots comparing actual and predicted rentals for the hourly baseline and Poisson GAM on the held-out hours](docs/figures/actual-vs-predicted.png)

## Problem Statement

Estimate the number of bikes rented in a given operating hour. The baseline tests how much calendar and weather features add beyond the average historical demand at that hour of day.

## Dataset

The repository includes [Seoul Bike Sharing Demand](https://archive.ics.uci.edu/dataset/560/seoul%2Bbike%2Bsharing%2Bdemand) from the UCI Machine Learning Repository as [`SeoulBikeData.csv`](SeoulBikeData.csv). The notebook retains all 8,465 operating hours, including hours with zero rentals. It randomly splits hourly records using seed 42 into 5,925 training, 1,270 validation, and 1,270 test records.

## Methodology

1. Validate the timestamps and rental counts, then encode calendar features and identify operating hours.
2. Fit a baseline that predicts the mean training-set demand for each hour of day.
3. Fit a Poisson GAM on the training set with a cyclic hour spline (16 basis functions), weather splines (10 basis functions each), calendar factors, and hour interactions for weekends and holidays. The spline smoothing penalty is fixed at 10.
4. Check convergence and validation predictions, then evaluate both models on the held-out test records. Explore hourly errors and weather partial effects.

## Installation

Use Python 3.12. The notebook was developed with Python 3.12.3.

```bash
git clone https://github.com/hoang3003/Data_visualization_final_project.git
cd Data_visualization_final_project
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
python -m pip install -r requirement.txt
```

## Usage

From the repository root, open [`Gam_poisson.ipynb`](Gam_poisson.ipynb) in VS Code with the Jupyter extension, select the `.venv` kernel, and run all cells. The notebook expects the bundled CSV alongside it and displays the metrics and figures inline.

## Repository Structure

| Path | Purpose |
| --- | --- |
| [`Gam_poisson.ipynb`](Gam_poisson.ipynb) | Data checks, exploratory analysis, fit, evaluation, and interpretation |
| [`SeoulBikeData.csv`](SeoulBikeData.csv) | Input dataset |
| [`requirement.txt`](requirement.txt) | Pinned notebook dependencies |
| [`docs/figures/`](docs/figures/) | Figure exported from the saved evaluation output |

## Limitations

- Randomly sampled hours can be close in time across splits. A chronological holdout would be needed to measure future-period forecasting performance.
- The model covers operating hours in one city. Using it for future hours would require weather inputs available at prediction time.
- Partial effects describe associations in the fitted model. They do not establish causal effects.
