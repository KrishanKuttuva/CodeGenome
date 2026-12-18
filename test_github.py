
import asyncio

from app.services.github_service import GitHubService


async def main():

    github = GitHubService()

    url = "https://github.com/tiangolo/fastapi"

    print("Fetching repository information...")

    info = await github.get_repository_info(url)

    print("\nREPOSITORY INFORMATION")
    print("----------------------")
    print(info)

    print("\nFetching repository file structure...")

    files = await github.get_repository_tree(
        info["owner"],
        info["name"],
        info["default_branch"]
    )

    print("\nTOTAL FILES:", len(files))

    print("\nFIRST 15 FILES:")

    for file in files[:15]:
        print(file["path"])


asyncio.run(main())
