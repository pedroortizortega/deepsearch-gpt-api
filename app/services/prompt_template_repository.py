import json
from pathlib import Path
from typing import Any, Dict


class PromptTemplateRepository:
    def __init__(self, template_path: str) -> None:
        self._template_path = Path(template_path)

    def load_template(self) -> Dict[str, Any]:
        if not self._template_path.exists():
            raise FileNotFoundError(
                f"Prompt template not found at {self._template_path.as_posix()}"
            )

        with self._template_path.open("r", encoding="utf-8") as file:
            return json.load(file)
