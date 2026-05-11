import json

from etl.extract import extract_org_repos
from etl.transform import transform_repos
from etl.load import load_data


def run_pipeline():

    # Extract data
    raw_data = extract_org_repos()

    print("Data extracted successfully!")

    # Save raw JSON
    with open("data/raw/github_raw.json", "w", encoding="utf-8") as f:
        json.dump(raw_data, f, indent=4)

    print("Raw data saved!")

    # Transform data
    df = transform_repos(raw_data)

    print("Data transformed successfully!")

    # Save cleaned CSV
    df.to_csv(
        "data/processed/github_cleaned.csv",
        index=False
    )

    print("Processed data saved!")

    # Load into PostgreSQL
    load_data(df)

    print("Data loaded successfully!")

    print("ETL Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()