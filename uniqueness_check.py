import pandas as pd

df = pd.read_csv("master_vocabulary.csv")

print()

print(
    "Unique Words:",
    df["Word"].nunique()
)

print(
    "Total Records:",
    len(df)
)

print()

print(
    "Uniqueness Ratio:",
    round(
        df["Word"].nunique()
        /
        len(df)
        * 100,
        2
    ),
    "%"
)