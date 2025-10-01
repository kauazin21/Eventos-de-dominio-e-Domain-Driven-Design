# domain/category.py
import uuid
from dataclasses import dataclass, field
from typing import Optional, List, Dict, Any

from events.category_events import (
    CategoryCreated,
    CategoryUpdated,
    CategoryActivated,
    CategoryDeactivated,
)

MAX_NAME = 255

@dataclass
class Category:
    name: str
    description: str = ""
    is_active: bool = True
    id: Optional[str] = field(default=None)
    events: List = field(default_factory=list, init=False, repr=False)

    def __post_init__(self):
        # Se id não vier, geramos e registramos o evento de criação.
        # Se id vier (reconstrução via from_dict), não criamos o evento "created".
        if not self.id:
            self.id = str(uuid.uuid4())
            self.events.append(CategoryCreated(
                category_id=self.id,
                name=self.name,
                description=self.description,
                is_active=self.is_active
            ))

        # validação/normatização
        self.name = self._validate_name(self.name)
        self.description = self.description or ""
        self.is_active = bool(self.is_active)

    # ---- Validação ----
    @staticmethod
    def _validate_name(name: str) -> str:
        if not isinstance(name, str):
            raise TypeError("name deve ser string")
        n = name.strip()
        if not n:
            raise ValueError("name é obrigatório")
        if len(n) > MAX_NAME:
            raise ValueError(f"name deve ter no máximo {MAX_NAME} caracteres")
        return n

    # ---- Comportamentos que geram eventos ----
    def update(self, *, name: Optional[str] = None, description: Optional[str] = None) -> None:
        old_name = self.name
        old_description = self.description
        updated = False

        if name is not None and name != self.name:
            self.name = self._validate_name(name)
            updated = True

        if description is not None and description != self.description:
            self.description = description
            updated = True

        if updated:
            self.events.append(CategoryUpdated(
                category_id=self.id,
                old_name=old_name,
                new_name=self.name,
                old_description=old_description,
                new_description=self.description
            ))

    def activate(self) -> None:
        if not self.is_active:
            self.is_active = True
            self.events.append(CategoryActivated(category_id=self.id))

    def deactivate(self) -> None:
        if self.is_active:
            self.is_active = False
            self.events.append(CategoryDeactivated(category_id=self.id))

    # ---- Serialização / Desserialização ----
    def to_dict(self) -> Dict[str, Any]:
        """
        Retorna dicionário simples com os atributos (não inclui eventos).
        Inclui class_name para identificar a entidade.
        """
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "is_active": self.is_active,
            "class_name": self.__class__.__name__
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Category":
        """
        Reconstrói uma instância a partir de dicionário.
        Observação: se o dicionário tiver 'id', __post_init__ não disparará
        o evento CategoryCreated (comportamento desejado para carga da DB).
        """
        return cls(
            id=data.get("id"),
            name=data.get("name", ""),
            description=data.get("description", ""),
            is_active=data.get("is_active", True)
        )

    # ---- Eventos utilitários ----
    def clear_events(self) -> List:
        """Retorna e limpa a lista de eventos pendentes."""
        collected = self.events[:]
        self.events.clear()
        return collected

    # ---- Representações ----
    def __str__(self) -> str:
        return f"{self.name} | {self.description} ({self.is_active})"

    def __repr__(self) -> str:
        return f"<Category {self.name} ({self.id})>"