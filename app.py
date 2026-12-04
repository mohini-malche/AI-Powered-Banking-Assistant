from generator import generate_testcases
import pandas as pd
import os
from datetime import datetime

requirements_folder = "../requirements"
output_folder = "../testcases"

for file_name in os.listdir(requirements_folder):

    if file_name.endswith(".txt"):

        print(f"Processing {file_name}")

        with open(
            f"{requirements_folder}/{file_name}",
            "r",
            encoding="utf-8"
        ) as file:

            requirement = file.read()

        result = generate_testcases(requirement)

        rows = []

        for line in result.split("\n"):

            line = line.strip()

            if "|" in line:

                parts = line.split("|")

                if len(parts) == 5:
                    rows.append(parts)

        print(rows)

        df = pd.DataFrame(
            rows,
            columns=[
                "TC_ID",
                "Scenario",
                "Type",
                "Priority",
                "Automation"
            ]
        )

    from datetime import datetime

    today = datetime.now().strftime("%Y-%m-%d")

    excel_name = file_name.replace(
    ".txt",
    f"_{today}.xlsx"
)
    df.to_excel(
            f"{output_folder}/{excel_name}",
            index=False
        )

    print(f"{excel_name} generated")

print("All files processed successfully")