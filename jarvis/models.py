from pydantic import BaseModel, Field
from typing import Optional

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)

class EmailDraftRequest(BaseModel):
    to: str = Field(min_length=3, max_length=320)
    subject: str = Field(min_length=1, max_length=500)
    body: str = Field(min_length=1, max_length=20000)

class EmailSendRequest(EmailDraftRequest):
    approval_token: str = Field(min_length=8)

class ApprovalRequest(BaseModel):
    approved: bool
