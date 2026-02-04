from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.services.openai_client import OpenAIClient, OpenAIClientError
from app.services.prompt_service import PromptService
from app.services.prompt_template_repository import PromptTemplateRepository

router = APIRouter()


class DeepSearchRequest(BaseModel):
    rfc: str = Field(..., min_length=1, description="RFC del contribuyente")
    company_name: str = Field(..., min_length=1, description="Nombre de la empresa")


class DeepSearchResponse(BaseModel):
    prompt: str
    response: dict


def get_prompt_repository() -> PromptTemplateRepository:
    return PromptTemplateRepository(template_path="app/templates/prompt.json")


def get_prompt_service(
    repository: PromptTemplateRepository = Depends(get_prompt_repository),
) -> PromptService:
    return PromptService(repository=repository)


def get_openai_client() -> OpenAIClient:
    return OpenAIClient()


@router.post("/deepsearch", response_model=DeepSearchResponse)
async def deepsearch(
    payload: DeepSearchRequest,
    prompt_service: PromptService = Depends(get_prompt_service),
    client: OpenAIClient = Depends(get_openai_client),
) -> DeepSearchResponse:
    prompt = prompt_service.build_prompt(rfc=payload.rfc, company_name=payload.company_name)

    try:
        response = await client.send_prompt(prompt)
    except OpenAIClientError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc

    return DeepSearchResponse(prompt=prompt, response=response)
