
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, HttpUrl

from app.services.github_service import GitHubService

router = APIRouter(prefix="/github", tags=["GitHub"])

github_service = GitHubService()


class RepositoryRequest(BaseModel):
    url: HttpUrl


@router.post("/analyze")
async def analyze_repository(request: RepositoryRequest):

    try:
        url = str(request.url)

        info = await github_service.get_repository_info(url)

        files = await github_service.get_repository_tree(
            info["owner"],
            info["name"],
            info["default_branch"]
        )

        return {
            "repository": info,
            "total_files": len(files),
            "files": files
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))
