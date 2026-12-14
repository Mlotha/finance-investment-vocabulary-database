import pandas as pd

df = pd.read_csv("master_vocabulary.csv")

output_file = "Finance_Investment_Master_Workbook.xlsx"

with pd.ExcelWriter(
        output_file,
        engine="openpyxl"
) as writer:

    df.sort_values(
        by="Word"
    ).to_excel(
        writer,
        sheet_name="Master Vocabulary",
        index=False
    )

    categories = df["Category"].unique()

    for category in categories:

        sheet_df = df[
            df["Category"] == category
        ]

        sheet_df.sort_values(
            by="Word"
        ).to_excel(
            writer,
            sheet_name=category[:31],
            index=False
        )

print()
print("=" * 50)
print("Workbook created successfully!")
print(f"Total words loaded: {len(df)}")
print(f"Categories found: {len(categories)}")
print("=" * 50)