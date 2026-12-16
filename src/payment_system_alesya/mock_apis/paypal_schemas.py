from pydantic import BaseModel, ConfigDict, Field


class GetPaymentRequest(BaseModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=True)

    payment_id: str = Field(min_length=1)


class CreatePaymentRequest(BaseModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=True)

    user_id: str = Field(min_length=1)
    amount_cents: int = Field(gt=0)
