import pandas as pd


# Function to transform raw GitHub API data
def transform_repos(raw_data):

    # Convert raw JSON data into DataFrame
    df = pd.json_normalize(raw_data)

    print("Original Shape:", df.shape)

    # Select important columns only
    df = df[
        [
            "id",
            "name",
            "full_name",
            "html_url",
            "language",
            "stargazers_count",
            "forks_count",
            "open_issues_count",
            "created_at",
            "updated_at",
            "owner.login"
        ]
    ]

    # Rename columns
    df = df.rename(columns={
        "owner.login": "owner_name"
    })

    # Convert date columns into datetime format
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["updated_at"] = pd.to_datetime(df["updated_at"])

    # Fill missing language values
    df["language"] = df["language"].fillna("Unknown")

    # Remove duplicate repositories
    df = df.drop_duplicates(subset=["id"])

    # Create new derived column
    df["total_engagement"] = (
        df["stargazers_count"] +
        df["forks_count"]
    )

    print("Cleaned Shape:", df.shape)

    return df