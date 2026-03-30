# Chicago Public Schools: ACT vs School Factors (2011–2012)

This project analyzes the `chicago_public_schools_progress_report_cards_2011_2012.csv` dataset and generates a set of charts focused on how school-level factors relate to student outcomes—especially **11th grade ACT (2011)** and **graduation rate**.

## Charts (already generated)

The `scripts/analysis.py` script writes PNGs into the `charts/` folder. These images are embedded below for GitHub.

### Top schools by graduation rate

![Top schools by graduation rate](charts/top_graduation_schools.png)

### Attendance vs ACT

![Attendance vs ACT](charts/attendance_vs_act.png)

### Correlation heatmap (factors vs ACT)

![ACT correlation heatmap](charts/act_correlation_heatmap.png)

### Top schools by ACT score

![Top schools by ACT score](charts/top_act_schools.png)

### ACT score distribution

![ACT score distribution](charts/act_distribution.png)

### ACT scores by school type

![ACT scores by school type](charts/act_by_school_type.png)

## What `scripts/analysis.py` does

The script connects to a local MySQL database and runs a series of SQL queries, then performs light data cleaning (e.g., converting percentage strings to numbers and dropping `NDA` rows), and finally builds the charts:

1. Top 10 schools by `Graduation Rate %`
2. Scatter plot of `Average Student Attendance` vs `11th Grade Average ACT (2011)`
3. Correlation heatmap using `Safety Score`, `Environment Score`, `Instruction Score`, `Teachers Score`, `Average Student Attendance`, and `11th Grade Average ACT (2011)`
4. Top 10 schools by `11th Grade Average ACT (2011)`
5. Histogram of `11th Grade Average ACT (2011)`
6. Boxplot of `11th Grade Average ACT (2011)` grouped by `Elementary, Middle, or High School`

## Requirements

Install Python dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

This repo uses:

- `pandas` (data handling / SQL reads)
- `matplotlib` and `seaborn` (charting)
- `mysql-connector-python` (MySQL connection)

## How to run (re-generate the charts)

1. Create/load the dataset into MySQL.
   - The script expects a table named:
     - `chicago_public_schools_progress_report_cards_2011_2012`
   - Column names must match the CSV header (including spaces).
2. Update the MySQL connection settings in `scripts/analysis.py` (host/user/password/port/database).
3. Run the script:

```bash
python scripts/analysis.py
```

Outputs:

- `charts/top_graduation_schools.png`
- `charts/attendance_vs_act.png`
- `charts/act_correlation_heatmap.png`
- `charts/top_act_schools.png`
- `charts/act_distribution.png`
- `charts/act_by_school_type.png`

## How to add (or replace) images in this README

GitHub renders images referenced by relative paths. For example, since the file is in `charts/`, the Markdown for an image is:

```md
![Alt text](charts/top_act_schools.png)
```

To add a new chart image:

1. Put the image file into the repo (commonly inside `charts/`)
2. Add a Markdown line like `![Your caption](charts/your_image_filename.png)`

## Security note

This project’s analysis script currently contains MySQL credentials in code. For a public GitHub repo, replace hardcoded credentials with environment variables or a config file and remove sensitive values from version control.

