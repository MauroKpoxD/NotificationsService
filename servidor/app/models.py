from pydantic import BaseModel, Field, model_validator
from typing import Optional, List
from enum import Enum

class ChannelEnum(str, Enum):
    desktop = "desktop"
    email = "email"
    telegram = "telegram"
    slack = "slack"

class NotificationRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    message: str = Field(..., min_length=1, max_length=500)
    icon: Optional[str] = None
    sound: Optional[str] = None
    channels: List[ChannelEnum] = [ChannelEnum.desktop]
    recipient: Optional[str] = None

    @model_validator(mode='after')
    def check_recipient_for_email(self):
        if ChannelEnum.email in self.channels and not self.recipient:
            raise ValueError('recipient requerido para canal email')
        return self