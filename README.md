# Environmental hazard alerts

[![tests](https://github.com/afnanamirruddin/python-environmental-hazard-alerts/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-environmental-hazard-alerts/actions/workflows/tests.yml)
[![Open tsunami_alert.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-environmental-hazard-alerts/blob/main/tsunami_alert.ipynb)
[![Open air_quality_recorder.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-environmental-hazard-alerts/blob/main/air_quality_recorder.ipynb)

Two decision programs for an environmental agency, each written in Python from a flowchart: a tsunami alert that picks a response from wave height and region, and an air quality recorder that collects a month of daily API readings and labels each one.

| Notebook | Python ideas |
|---|---|
| `tsunami_alert.ipynb` | nested `if` |
| `air_quality_recorder.ipynb` | `if/elif` on the month, a counted `for` loop, a validation loop, banded classification |

## Tsunami alert

| Wave height | Alert | Asia | Other region |
|---|---|---|---|
| 1 m to below 8 m | The tsunami is strong | Send a research team | Keep on monitoring |
| 8 m and above | The tsunami is destructive | Send a rescue team | Keep on monitoring |
| below 1 m | Keep on monitoring | | |

```mermaid
flowchart TD
    A[Read wave_height] --> B{1 <= h < 8?}
    B -- yes --> C[The tsunami is strong] --> D[Read region]
    D --> E{Asia?}
    E -- yes --> F[Send a research team]
    E -- no --> G[Keep on monitoring]
    B -- no --> H{h >= 8?}
    H -- yes --> I[The tsunami is destructive] --> J[Read region]
    J --> K{Asia?}
    K -- yes --> L[Send a rescue team]
    K -- no --> G
    H -- no --> G
```

```text
Enter the wave height (m): 8.5
The tsunami is destructive
Enter the affected region (Asia/Africa): Asia
Send a rescue team
```

## Air quality recorder

| Month | Readings |
|---|---|
| April, June, September, November | 30 |
| February | 29 in a leap year, else 28 |
| other months | 31 |

| API | Status |
|---|---|
| 0 to 50 | Good |
| 51 to 100 | Moderate |
| 101 to 200 | Unhealthy |
| 201 to 300 | Very Unhealthy |
| above 300 | Hazardous |

```mermaid
flowchart TD
    A[Read month] --> B{Apr, Jun, Sep, Nov?}
    B -- yes --> C[n = 30]
    B -- no --> D{February?}
    D -- yes --> E{Leap year?}
    E -- yes --> F[n = 29]
    E -- no --> G[n = 28]
    D -- no --> H[n = 31]
    C & F & G & H --> I[Repeat n times: read API, reject negatives, print status]
```

Sample run (February, not a leap year, with one negative reading rejected):

```text
Enter the month: February
Is it a leap year? (Y/N): N
February: enter 28 API readings.
Day 1 API: 45
Day 1: API 45 - Good
Day 2 API: 60
Day 2: API 60 - Moderate
Day 3 API: 120
Day 3: API 120 - Unhealthy
Day 4 API: 250
Day 4: API 250 - Very Unhealthy
Day 5 API: 320
Day 5: API 320 - Hazardous
Day 6 API: -5
API cannot be negative. Enter again.
Day 6 API: 50
Day 6: API 50 - Good
Day 7 API: 101
Day 7: API 101 - Unhealthy
Day 8 API: 30
Day 8: API 30 - Good
Day 9 API: 30
Day 9: API 30 - Good
Day 10 API: 30
Day 10: API 30 - Good
Day 11 API: 30
Day 11: API 30 - Good
Day 12 API: 30
Day 12: API 30 - Good
Day 13 API: 30
Day 13: API 30 - Good
Day 14 API: 30
Day 14: API 30 - Good
Day 15 API: 30
Day 15: API 30 - Good
Day 16 API: 30
Day 16: API 30 - Good
Day 17 API: 30
Day 17: API 30 - Good
Day 18 API: 30
Day 18: API 30 - Good
Day 19 API: 30
Day 19: API 30 - Good
Day 20 API: 30
Day 20: API 30 - Good
Day 21 API: 30
Day 21: API 30 - Good
Day 22 API: 30
Day 22: API 30 - Good
Day 23 API: 30
Day 23: API 30 - Good
Day 24 API: 30
Day 24: API 30 - Good
Day 25 API: 30
Day 25: API 30 - Good
Day 26 API: 30
Day 26: API 30 - Good
Day 27 API: 30
Day 27: API 30 - Good
Day 28 API: 30
Day 28: API 30 - Good
```

## Test cases

| ID | Notebook | Input | Expected |
|---|---|---|---|
| HA-01 | tsunami | 0.5 | Keep on monitoring, no region asked |
| HA-02 | tsunami | 1, Asia | strong, Send a research team (lower edge) |
| HA-03 | tsunami | 7.9, Africa | strong, Keep on monitoring |
| HA-04 | tsunami | 8, asia | destructive, Send a rescue team (edge, lowercase) |
| HA-05 | tsunami | 12, Africa | destructive, Keep on monitoring |
| HA-06 | air quality | April / June / September / November | 30 readings |
| HA-07 | air quality | February, Y / February, N | 29 / 28 readings |
| HA-08 | air quality | January, `march` | 31 readings |
| HA-09 | air quality | 0, 50, 51, 100, 101, 200, 201, 300, 301 | each band and its edges |
| HA-10 | air quality | -5 then 40 | rejected once, then Good |

## Limitations

- A misspelt month counts as a 31-day month, as in the flowchart.
- Non-numeric input raises `ValueError`.
- The API bands follow the exercise; check your local agency's bands before using them for real.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook tsunami_alert.ipynb
```

Open `tsunami_alert.ipynb` or `air_quality_recorder.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
