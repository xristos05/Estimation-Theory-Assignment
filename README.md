# Estimation Theory Assignment: TDOA localization

BLUE, MLE and Kalman tracking of a vehicle from time differences of arrival.
Deadline: Friday 8 January 2027, 23:59.

## Set up a new machine

```
git clone https://github.com/xristos05/Estimation-Theory-Assignment
cd Estimation-Theory-Assignment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Copy `TDOA_AUTH.mat` into `data/` (it is not stored in git), then run
`python code/main.py 1`.

Run `git pull` before you start working and commit + `git push` when you stop.

## Layout

| Path | Content | In the ZIP? |
|---|---|---|
| `code/` | `main.py`, `common.py`, one file per section | yes |
| `figures/`, `results/` | generated plots and CSV files | yes |
| `conversations/` | `section_1.json` ... `section_6.json` | yes |
| `README.txt` | instructions for the grader | yes |
| `report/` | report source; the final `Report.pdf` goes in the ZIP root | PDF only |
| `data/` | the common data file | no |
| `README.md`, `requirements.txt` | for us | no |

## Program

One separate chat per section.

- [ ] 25-26 Dec, chat 1: understand the problem, load data, geometry
- [ ] 27-28 Dec, chat 2: model, covariance, PDF, CRLB
- [ ] 29-30 Dec, chat 3: BLUE, MLE, likelihood surface
- [ ] 31 Dec - 1 Jan: break or catch-up
- [ ] 2-3 Jan, chat 4: Kalman filter
- [ ] 4-5 Jan, chat 5: Monte Carlo, CSV files, discussion
- [ ] 6 Jan, chat 6: assemble the report
- [ ] 7 Jan, chat 6: export JSON, build `Estimation_11373.zip`, test in a clean folder
- [ ] 8 Jan: spare day, submit before 23:59
