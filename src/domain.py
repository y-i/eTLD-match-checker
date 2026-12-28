from dataclasses import dataclass
from typing import Optional


@dataclass
class DomainData:
    subdomain: str
    root_domain: str
    etld: str
    tld: str


@dataclass
class DomainResult:
    is_valid: bool
    data: Optional[DomainData]
    public_suffix: Optional[str] = None

    @classmethod
    def for_public_suffix(cls, domain: str) -> 'DomainResult':
        return cls(is_valid=False, data=None, public_suffix=domain.lower())
