# Water Photo Analyzer

A beginner-friendly Streamlit prototype for documenting a phone-based water-test workflow. It includes a welcome screen, separate public-user and field-researcher views, kit-preparation reminders, a photo preview step, optional user-entered context, and a results screen.

## Run it

This repository is set up for Python 3.14 and `uv`.

```bash
uv sync
uv run streamlit run streamlit_app.py
```

Streamlit prints a local address to open in a browser. In GitHub Codespaces, the configured port 8501 can be forwarded as a preview.

## What is in this prototype

- A guided checklist reminds users to follow their kit's own instructions for sample volume, reagent order, reaction time, and disposal.
- Users may upload a photo for preview. **No real-photo measurement or analyte estimate is performed.**
- Researchers can enter raw pH and nitrate values shown by their kit. These are recorded as user-entered readings, not calculated from the image or converted between units.
- Public users get plain-language explanations without a drinkability verdict.
- Optional location and weather notes appear only after the user opts in; details are typed manually. The app does not request device location or fetch live weather.
- Copper is shown as a planned, unvalidated channel with no value or estimate.
- Example values and colour squares are explicitly labelled **DEMO** and are not sample results.

## Important limits

This interface has no assay calibration, validated real-photo analysis, copper result, diagnostic capability, or drinking-water safety determination. It does not compare values to regulatory thresholds. Use the kit's validated protocol and appropriate accredited testing for any real-world decision. No account, database, or long-term results storage is implemented.

## Software tests

```bash
uv run python -m unittest discover -s tests -v
```
