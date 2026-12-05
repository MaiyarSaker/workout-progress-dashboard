# Workout Progress Dashboard

An interactive Streamlit dashboard to track strength progression over a 16-week gym program, built from my own training log.

![Dashboard demo](assets/demo.gif)

## Why this project

I wanted to see how my performance at the gym evolved over a 16-week training program, and to measure my progression with numbers rather than feelings. After every session I logged each set by hand in an Excel file (exercise, load, reps, RIR). This dashboard turns that raw log into clear metrics and charts, per muscle group and per exercise.

## Features

- **Training overview**: number of weeks and sessions, sessions per week, most and least frequent exercises.
- **Muscle group pages**: Shoulders, Back, Chest, Biceps, Triceps and Legs, each with:
  - a global progression score for the muscle group,
  - a progression score per exercise, shown in green or red,
  - a week-by-week table of the best estimated 1RM.
- **Exercise detail**: pick an exercise and view its max e1RM, max load and total volume per week.

## Screenshots

**Muscle group overview**: progression per exercise and best e1RM per week

![Shoulders page](assets/demo_shoulders.png)

**Exercise detail**: e1RM, load and volume over the 16 weeks

![Exercise detail](assets/demo_specific_exercice.png)

## How progression is measured

- **Estimated 1RM (e1RM)**: the heaviest load I could lift for one rep, estimated from each set with an Epley-style formula that takes reps in reserve (RIR) into account:

  `e1RM = load × (1 + (reps + RIR) / 30)`

  For bodyweight exercises (dips, pull-ups), my body weight is added to the extra load.
- **Progression score**: for each exercise, a linear trend is fitted on the best e1RM of each week. The score is the percentage change between the start and the end of that trend line, which makes it less sensitive to a single good or bad session.
- **Muscle group score**: the average of the scores of its exercises. An exercise that trains several muscles (for example, chest press for chest and shoulders) counts for each of them.

## Tech stack

- **Python**
- **Streamlit**: multi-page app and navigation
- **pandas / NumPy**: data cleaning, aggregation and trend fitting
- **Plotly**: interactive charts

## Getting started

Requires Python 3.11 or later.

```bash
git clone https://github.com/MaiyarSaker/workout-progress-dashboard.git
cd workout-progress-dashboard
python -m venv .venv
.venv\Scripts\activate        # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run Framework/dashboard/app.py
```

The app opens in your browser with my training data already loaded.

## Data format

The dashboard reads an Excel file with one row per set. The columns used are:

| Column | Description |
|---|---|
| `Semaine` | Week number in the program (1 to 16) |
| `Séance` | Session name (e.g. Push, Pull, Legs) |
| `Exercice` | Exercise name |
| `Muscle` | Muscle group(s) trained (e.g. `Pecs + épaules`) |
| `Charge` | Load in kg |
| `Rep` | Reps performed |
| `RIR` | Reps in reserve |
| `Volume` | Load × reps |

My own log is in [`data/Recomp_stats.xlsx`](data/Recomp_stats.xlsx).

## Project structure

```
├── Framework/
│   ├── EDA.ipynb                 # exploratory data analysis
│   └── dashboard/
│       ├── app.py                # entry point and navigation
│       ├── Home.py               # data loading and global overview
│       ├── utils.py              # data processing and chart functions
│       ├── <muscle>.py           # muscle group overview pages
│       ├── <muscle>_selection.py # exercise detail pages
│       ├── images/               # page banners
│       └── .streamlit/           # theme configuration
├── data/                         # training log
├── assets/                       # README images
└── requirements.txt
```

## Author

**Maiyar Saker**, [GitHub](https://github.com/MaiyarSaker)
