from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints


NonEmpty = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1)
]

Category = Literal["billing", "technical", "refund", "feature_request", "general"]
Sentiment = Literal["positive", "neutral", "negative"]
Urgency = Literal["low", "medium", "high"]


class EmailInput(BaseModel):
    model_config = ConfigDict(extra="forbid")

    sender_name: Annotated[str, StringConstraints(
        strip_whitespace=True, min_length=1, max_length=120
    )]
    subject: Annotated[str, StringConstraints(
        strip_whitespace=True, min_length=1, max_length=300
    )]
    body: Annotated[str, StringConstraints(
        strip_whitespace=True, min_length=1, max_length=20000
    )]


class EmailAnalysis(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    category: Category
    sentiment: Sentiment
    urgency: Urgency
    summary: NonEmpty
    key_details: list[str]


class ReplyDraft(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    subject: NonEmpty
    body: NonEmpty
    needs_human_review: bool


class EmailResponse(BaseModel):
    analysis: EmailAnalysis
    reply: ReplyDraft