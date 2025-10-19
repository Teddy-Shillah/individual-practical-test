"""
Q6: Emerging Paradigms — Part A
Fetch and display user info from GitHub public API.
"""

import requests

def fetch_github_user(username: str):
    """Fetch and return GitHub user info as JSON."""
    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)
    response.raise_for_status()  # raise error for bad status
    return response.json()


if __name__ == "__main__":
    user = fetch_github_user("octocat")

    print("=== GitHub User Info ===")
    print("Username:", user["login"])
    print("Public Repositories:", user["public_repos"])
    print("Profile URL:", user["html_url"])