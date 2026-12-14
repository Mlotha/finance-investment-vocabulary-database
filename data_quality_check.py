import pandas as pd

print("\n=== DATA QUALITY CHECK ===\n")

df = pd.read_csv("master_vocabulary.csv")

print(f"Total Records: {len(df)}")
print()

# Check duplicates

duplicates = df[df.duplicated(subset=["Word"], keep=False)]

print(
    f"Duplicate Words Found: "
    f"{duplicates['Word'].nunique()}"
)

if not duplicates.empty:

    print("\nDuplicate Entries:")
    print(
        duplicates[
            ["Word", "Category"]
        ].sort_values("Word")
        .to_string(index=False)
    )

print()

# Check for missing values

missing = df.isnull().sum()

print("Missing Values:")
print(missing)

print()

# Check category counts

print("Category Counts:")

print(
    df["Category"]
    .value_counts()
)

print()

# Check short definitions

short_defs = df[
    df["Definition"]
    .str.len() < 15
]

print(
    f"Potential Weak Definitions: "
    f"{len(short_defs)}"
)

print()

# Check exact duplicate rows

full_dupes = df.duplicated().sum()

print(
    f"Full Duplicate Rows: "
    f"{full_dupes}"
)

print()

print("=== AUDIT COMPLETE ===")