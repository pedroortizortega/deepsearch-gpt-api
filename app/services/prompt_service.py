from typing import Any, Dict

from app.services.prompt_template_repository import PromptTemplateRepository


class PromptService:
    def __init__(self, repository: PromptTemplateRepository) -> None:
        self._repository = repository

    def build_prompt(self, rfc: str, company_name: str) -> str:
        template_payload = self._repository.load_template()
        template = self._extract_template(template_payload)
        return template.format(rfc=rfc, company_name=company_name)

    @staticmethod
    def _extract_template(payload: Dict[str, Any]) -> str:
        template = payload.get("template")
        if not isinstance(template, str) or not template.strip():
            raise ValueError("Template must be a non-empty string under the 'template' key")
        return template
