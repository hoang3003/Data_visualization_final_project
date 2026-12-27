"""Execute the notebook and check that it reproduces the documented test results."""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "Gam_poisson.ipynb"


if __name__ == "__main__":
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    notebook.cells.append(
        nbformat.v4.new_code_cell(
            """
assert (len(train_data), len(validation_data), len(test_data)) == (5925, 1270, 1270)
gam = test_results.loc["Poisson GAM"]
baseline = test_results.loc["Hourly baseline"]
np.testing.assert_allclose(
    gam[["MAE", "RMSE"]].to_numpy(),
    [138.81, 221.82],
    atol=0.05,
    rtol=0,
)
assert abs(gam["R²"] - 0.883) < 0.001
assert round(100 * (1 - gam["MAE"] / baseline["MAE"]), 1) == 66.3
"""
        )
    )
    NotebookClient(notebook, timeout=180, resources={"metadata": {"path": str(ROOT)}}).execute()
    print("Notebook executed and test metrics reproduced.")
