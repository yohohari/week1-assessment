# Week 1 Assessment: Chennai Weather

## Setup

Run all analysis commands from the repository root. This is a clearly labeled synthetic Chennai weather sample, not a set of official observations.

1. Create and activate a virtual environment: `python -m venv .venv` and `.\.venv\Scripts\Activate.ps1`.
2. Install notebook and export dependencies: `python -m pip install -r requirements.txt`.
3. Open `notebooks\chennai_analysis.ipynb` in VS Code with the Python and Jupyter extensions.
4. Execute and save all notebook cells, or run `python -m nbconvert --to notebook --execute --inplace notebooks\chennai_analysis.ipynb`.
5. Export the notebook script with `python -m nbconvert --to script --output-dir src notebooks\chennai_analysis.ipynb`.

## Summary of findings

- The synthetic sample contains 12 daily rows for January 1 to January 12, 2026.
- Mean daily mean-temperature is 30.88 C; values range from 29.5 C to 32.5 C.
- Sample rainfall totals 28.0 mm, with 5 wet days.
- January 8 is the wettest sample date, with 11.0 mm of rainfall.
- Results describe synthetic data only and are not official Chennai observations.
