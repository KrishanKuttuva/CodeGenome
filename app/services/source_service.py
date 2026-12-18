
import os
import base64
import asyncio
import httpx

from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


class SourceService:

    API_URL = "https://api.github.com"

    SUPPORTED_EXTENSIONS = (".py",)

    HEADERS = {
        "Accept": "application/vnd.github+json",
    }

    if GITHUB_TOKEN:
        HEADERS["Authorization"] = f"Bearer {GITHUB_TOKEN}"

    async def download_python_files(
        self,
        owner: str,
        repo: str,
        branch: str,
        repository_files: list
    ):

        source_files = []

        python_files = [
            file for file in repository_files
            if file["path"].endswith(self.SUPPORTED_EXTENSIONS)
            and file.get("size", 0) <= 500_000
        ]

        timeout = httpx.Timeout(20.0)

        limits = httpx.Limits(
            max_connections=10,
            max_keepalive_connections=5
        )

        semaphore = asyncio.Semaphore(10)

        async with httpx.AsyncClient(
            timeout=timeout,
            limits=limits,
            follow_redirects=True,
            headers=self.HEADERS,
        ) as client:

            async def download_file(file):

                async with semaphore:

                    path = file["path"]

                    url = (
                        f"{self.API_URL}/repos/{owner}/{repo}"
                        f"/contents/{path}"
                    )

                    try:
                        response = await client.get(
                            url,
                            params={"ref": branch}
                        )

                        if response.status_code != 200:
                            return None

                        data = response.json()

                        if data.get("encoding") != "base64":
                            return None

                        content = base64.b64decode(
                            data["content"]
                        ).decode("utf-8", errors="replace")

                        return {
                            "path": path,
                            "content": content,
                            "size": file.get("size", 0)
                        }

                    except (httpx.HTTPError, ValueError):
                        return None

            results = await asyncio.gather(
                *(download_file(file) for file in python_files)
            )

            source_files = [
                result for result in results
                if result is not None
            ]

        return source_files
