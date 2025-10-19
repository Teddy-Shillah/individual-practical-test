# question6_cloud.py
"""
Q6: Emerging Paradigms — Part C
Run GitHub API and Open-Meteo API concurrently.
"""

import aiohttp
import asyncio

USERS = ["octocat", "torvalds", "mojombo"]

async def fetch_github_user(session, username):
    url = f"https://api.github.com/users/{username}"
    async with session.get(url) as response:
        data = await response.json()
        return {
            "login": data.get("login"),
            "public_repos": data.get("public_repos", 0),
            "url": data.get("html_url")
        }

async def fetch_weather(session):
    url = "https://api.open-meteo.com/v1/forecast?latitude=0.3&longitude=32.6&current_weather=true"
    async with session.get(url) as response:
        data = await response.json()
        return data.get("current_weather", {})

async def main():
    async with aiohttp.ClientSession() as session:
        github_task = asyncio.gather(*(fetch_github_user(session, u) for u in USERS))
        weather_task = fetch_weather(session)

        github_users, weather = await asyncio.gather(github_task, weather_task)

        # sort users
        top_user = max(github_users, key=lambda x: x["public_repos"])

        print("=== Top GitHub User ===")
        print(f"{top_user['login']} → {top_user['public_repos']} repos")
        print(f"Profile: {top_user['url']}")
        print("\n=== Current Weather (Kampala region) ===")
        print(f"Temperature: {weather.get('temperature')}°C")
        print(f"Windspeed: {weather.get('windspeed')} km/h")

        print("\n=== Combined Summary ===")
        print(f"Top user: {top_user['login']} | Temperature: {weather.get('temperature')}°C")

if __name__ == "__main__":
    asyncio.run(main())
