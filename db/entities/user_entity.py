from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime

@dataclass
class UserEntity:
    user_id: str
    password: str
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    deleted_at: Optional[datetime] = None

    def to_dict(self, exclude_password=False) -> dict:
        data = asdict(self)
        if exclude_password: data.pop('password', None)
        return data