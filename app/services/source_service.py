
import httpx


class SourceService:

    API_URL = "https://api.github.com"

    SUPPORTED_EXTENSIONS = (".py",)

    async def download_python_files(
        self,
        owner: str,
        repo: str,
        branch: str,
        repository_files: list
    ):

        source_files = []

        async with httpx.AsyncClient(
            timeout=30,
            follow_redirects=True
        ) as client:

            for file in repository_files:

                path = file["path"]

                if not path.endswith(self.SUPPORTED_EXTENSIONS):
                    continue

                # Skip unusually large files (over 500 KB)
                if file.get("size", 0) > 500_000:
                    continue

                url = (
                    f"{self.API_URL}/repos/{owner}/{repo}"
                    f"/contents/{path}"
                )

                response = await client.get(
                    url,
                    params={"ref": branch}
                )

                if response.status_code != 200:
                    continue

                data = response.json()

                if data.get("encoding") != "base64":
                    continue

                import base64

                content = base64.b64decode(
                    data["content"]
                ).decode("utf-8", errors="replace")

                source_files.append({
                    "path": path,
                    "content": content,
                    "size": file.get("size", 0)
                })

        return source_files
