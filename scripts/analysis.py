import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# ---------------------------------
# Create Charts Folder
# ---------------------------------

os.makedirs("charts", exist_ok=True)


# ---------------------------------
# Database Connection
# ---------------------------------

connection = mysql.connector.connect(
    host="127.0.0.1",
    user="data_analyst",
    password="Data@1234",
    database="chicago_schools",
    port=3307
)


# =====================================================
# Analysis 1: Top Schools by Graduation Rate
# =====================================================

query = """
SELECT 
`Name of School`,
`Graduation Rate %`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE `Graduation Rate %` != 'NDA'
ORDER BY `Graduation Rate %` DESC
LIMIT 10
"""

df = pd.read_sql(query, connection)

df["Graduation Rate %"] = df["Graduation Rate %"].str.replace("%","")
df["Graduation Rate %"] = pd.to_numeric(df["Graduation Rate %"], errors="coerce")

plt.figure(figsize=(12,6))

plt.barh(
    df["Name of School"],
    df["Graduation Rate %"]
)

plt.title("Top 10 Schools by Graduation Rate")
plt.xlabel("Graduation Rate (%)")

plt.tight_layout()

plt.savefig("charts/top_graduation_schools.png")

plt.show()



# =====================================================
# Analysis 2: Attendance vs ACT
# =====================================================

query = """
SELECT 
`Average Student Attendance`,
`11th Grade Average ACT (2011)`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE 
`Average Student Attendance` != 'NDA'
AND `11th Grade Average ACT (2011)` != 'NDA'
"""

df = pd.read_sql(query, connection)

df["Average Student Attendance"] = df["Average Student Attendance"].str.replace("%","")

df["Average Student Attendance"] = pd.to_numeric(
    df["Average Student Attendance"], errors="coerce"
)

df["11th Grade Average ACT (2011)"] = pd.to_numeric(
    df["11th Grade Average ACT (2011)"], errors="coerce"
)

df = df.dropna()

plt.figure(figsize=(10,7))

plt.scatter(
    df["Average Student Attendance"],
    df["11th Grade Average ACT (2011)"],
    alpha=0.7
)

plt.title("Relationship Between Attendance and ACT Scores")
plt.xlabel("Average Student Attendance (%)")
plt.ylabel("ACT Score")

plt.grid(True)

plt.savefig("charts/attendance_vs_act.png")

plt.show()



# =====================================================
# Analysis 3: Factors Affecting Student Performance
# =====================================================

query = """
SELECT 
`Safety Score`,
`Environment Score`,
`Instruction Score`,
`Teachers Score`,
`Average Student Attendance`,
`11th Grade Average ACT (2011)`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE
`11th Grade Average ACT (2011)` != 'NDA'
"""

df = pd.read_sql(query, connection)

df["Average Student Attendance"] = df["Average Student Attendance"].str.replace("%","")

df["Average Student Attendance"] = pd.to_numeric(
    df["Average Student Attendance"], errors="coerce"
)

df["11th Grade Average ACT (2011)"] = pd.to_numeric(
    df["11th Grade Average ACT (2011)"], errors="coerce"
)

df["Safety Score"] = pd.to_numeric(df["Safety Score"], errors="coerce")
df["Environment Score"] = pd.to_numeric(df["Environment Score"], errors="coerce")
df["Instruction Score"] = pd.to_numeric(df["Instruction Score"], errors="coerce")
df["Teachers Score"] = pd.to_numeric(df["Teachers Score"], errors="coerce")

df = df.dropna()

correlation = df.corr()

plt.figure(figsize=(8,6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm"
)

plt.title("Factors Affecting Student ACT Scores")

plt.savefig("charts/act_correlation_heatmap.png")

plt.show()



# =====================================================
# Analysis 4: Top Schools by ACT Score
# =====================================================

query = """
SELECT
`Name of School`,
`11th Grade Average ACT (2011)`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE
`11th Grade Average ACT (2011)` != 'NDA'
ORDER BY `11th Grade Average ACT (2011)` DESC
LIMIT 10
"""

df = pd.read_sql(query, connection)

df["11th Grade Average ACT (2011)"] = pd.to_numeric(
    df["11th Grade Average ACT (2011)"], errors="coerce"
)

plt.figure(figsize=(12,6))

plt.barh(
    df["Name of School"],
    df["11th Grade Average ACT (2011)"]
)

plt.title("Top 10 Schools by ACT Score")
plt.xlabel("ACT Score")
plt.ylabel("School")

plt.tight_layout()

plt.savefig("charts/top_act_schools.png")

plt.show()


# =====================================================
# Analysis 5: ACT Score Distribution
# =====================================================

query = """
SELECT
`11th Grade Average ACT (2011)`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE
`11th Grade Average ACT (2011)` != 'NDA'
"""

df = pd.read_sql(query, connection)

df["11th Grade Average ACT (2011)"] = pd.to_numeric(
    df["11th Grade Average ACT (2011)"], errors="coerce"
)

df = df.dropna()

plt.figure(figsize=(10,6))

sns.histplot(
    df["11th Grade Average ACT (2011)"],
    bins=20,
    kde=True
)

plt.title("Distribution of ACT Scores Across Schools")
plt.xlabel("ACT Score")
plt.ylabel("Number of Schools")

plt.savefig("charts/act_distribution.png")

plt.show()


# =====================================================
# Analysis 6: ACT Scores by School Type
# =====================================================

query = """
SELECT
`Elementary, Middle, or High School`,
`11th Grade Average ACT (2011)`
FROM chicago_public_schools_progress_report_cards_2011_2012
WHERE
`11th Grade Average ACT (2011)` != 'NDA'
"""

df = pd.read_sql(query, connection)

df["11th Grade Average ACT (2011)"] = pd.to_numeric(
    df["11th Grade Average ACT (2011)"], errors="coerce"
)

df = df.dropna()

plt.figure(figsize=(10,6))

sns.boxplot(
    x="Elementary, Middle, or High School",
    y="11th Grade Average ACT (2011)",
    data=df
)

plt.title("ACT Scores by School Type")

plt.savefig("charts/act_by_school_type.png")

plt.show()