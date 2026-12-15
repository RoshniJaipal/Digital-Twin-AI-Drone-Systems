# Recorded network performance analysis

AI-assisted analysis of user-supplied public data.

Run `pip install -r requirements.txt` then `python Source_Code/analyze.py`.

Source: https://opsci.informatik.uni-rostock.de/repos/datasets/olqm/report.csv.gz

Historical wireless network measurements; not drone telemetry. Descriptive analysis only; no swarm control or flight validation.

Input rows: 27462; valid selected records: 15441; median RTT (source units): 11.871; mean loss (source units): 4.961.

Original report is conceptual; the appended results describe only the analysis actually executed. Research notebooks, if included, are third-party source material. Dataset redistribution terms have not been independently verified.


Data verification: run python Source_Code/validate.py after analyze.py. See Implementation_Results/validation_report.pdf. No physical validation claimed.
