from pathlib import Path
from dataclasses import dataclass
from abc import ABC, abstractmethod
from uuid import UUID

@dataclass
class Metadata:
    original_file_path: Path
    original_format: str
    owner: UUID
    file_lang: str | None = None

class HandlerModel(ABC):

    def __init__(self, path: Path, owner: UUID):
        self.path = path
        self.metadata = Metadata(
            original_file_path=path,
            original_format=path.suffix.lower(),
            owner=owner
        )
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def validate(self) -> bool:
        return self.path.exists() and self.path.is_file()

    @abstractmethod
    def load(self) -> None:
        pass

    @abstractmethod
    def get_markdown(self) -> str:
        pass

    def get_metadata(self) -> Metadata:
        return self.metadata