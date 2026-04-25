from dataclasses import dataclass, asdict
from typing import Optional
from datetime import datetime

@dataclass
class AuthEntity:
    user_id: str
    device_id: str
    ip_address: str
    refresh_token: Optional[str] = None
    login_at: Optional[datetime] = None
    created_at: Optional[datetime] = None

    def to_dict(self):
        data = asdict(self)
        return data