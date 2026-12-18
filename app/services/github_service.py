
import re
import httpx


class GitHubService:

    API_URL = "https://api.github.com"

    def parse_repository_url(self, url: str):
        pattern = r"github\.com/([^/]+)/([^/]+)"

        match = re.search(pattern, url)

        if not match:
            raise ValueError("Invalid GitHub repository URL")

        owner = match.group(1)
        repo = match.group(2).removesuffix(".git")

        return owner, repo

    async def get_repository_info(self, url: str):

        owner, repo = self.parse_repository_url(url)

        async with httpx.AsyncClient(
            timeout=30,
            follow_redirects=True
        ) as client:

            response = await client.get(
                f"{self.API_URL}/repos/{owner}/{repo}"
            )

            if response.status_code == 404:
                raise ValueError("Repository not found or is private")

            response.raise_for_status()

            data = response.json()

            return {
                "owner": owner,
                "name": repo,
                "description": data.get("description"),
                "default_branch": data.get("default_branch"),
                "stars": data.get("stargazers_count"),
                "language": data.get("language"),
                "url": data.get("html_url")
            }

    async def get_repository_tree(
        self, owner: str, repo: str, branch: str
    ):

        async with httpx.AsyncClient(
            timeout=30,
            follow_redirects=True
        ) as client:

            response = await client.get(
                f"{self.API_URL}/repos/{owner}/{repo}/git/trees/{branch}",
                params={"recursive": "1"}
            )

            response.raise_for_status()

            data = response.json()

            files = []

            for item in data.get("tree", []):

                if item["type"] == "blob":

                    files.append({
                        "path": item["path"],
                        "size": item.get("size", 0)
                    })

            return files
