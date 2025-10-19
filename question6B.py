# question6_async.py
"""
Q6: Emerging Paradigms — Part B
Concurrent GitHub user fetching using aiohttp + asyncio.
"""

import aiohttp
import asyncio

USERS = ["octocat", "torvalds", "mojombo", "defunkt", "pjhyett"]

async def fetch_user(session, username):
    url = f"https://api.github.com/users/{username}"
    async with session.get(url) as response:
        data = await response.json()
        return {
            "login": data.get("login"),
            "public_repos": data.get("public_repos", 0),
            "url": data.get("html_url")
        }

async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch_user(session, u) for u in USERS))
        # sort by number of public repositories
        sorted_results = sorted(results, key=lambda x: x["public_repos"], reverse=True)

        print("=== GitHub Users (Sorted by Public Repos) ===")
        for user in sorted_results:
            print(f"{user['login']}: {user['public_repos']} repos — {user['url']}")

if __name__ == "__main__":
    asyncio.run(main())
