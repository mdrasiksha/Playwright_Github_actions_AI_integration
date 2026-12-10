
import csv
from pathlib import Path

csv_path = (
    Path(__file__).resolve().parent
    / "test_data"
    / "login_data.csv"
)

with csv_path.open(
    mode="r",
    encoding="utf-8",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(
            row["test_id"],
            row["username"],
            row["expected_result"]
        )
