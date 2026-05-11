import requests
from config.config import cfg


# Function to extract repositories from GitHub API
def extract_org_repos():

    # GitHub API URL
    url = f"https://api.github.com/orgs/{cfg.GITHUB_ORG}/repos"

    # Headers for authentication
    headers = {}

    # Parameters for pagination
    params = {
        "per_page": cfg.PAGE_SIZE,
        "page": 1
    }

    # Empty list to store all repositories
    all_repos = []

    # Loop through pages
    while params["page"] <= cfg.MAX_PAGES:

        print(f"Fetching page {params['page']}...")

        # Send GET request
        response = requests.get(
            url,
            headers=headers,
            params=params
        )

        # Stop program if API request fails
        response.raise_for_status()

        # Convert JSON response into Python list
        data = response.json()

        # If no data found, stop loop
        if not data:
            print("No more data found.")
            break

        # Add current page data into main list
        all_repos.extend(data)

        # Move to next page
        params["page"] += 1

    print(f"Total repositories fetched: {len(all_repos)}")

    return all_repos
print(cfg.GITHUB_TOKEN)