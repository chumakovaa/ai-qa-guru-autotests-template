from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Config:
    base_url: str = ...

    timeout: float = ...

    poll_frequency: float = ...

    def with_(self, **options_to_override) -> "Config":
        return replace(self, **options_to_override)
