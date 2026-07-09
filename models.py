from pydantic import BaseModel, Field, field_validator


class PaymentBase(BaseModel):
    """
    Base model for payment information.
    """

    name: str = Field(..., description="Customer name")
    amount: float = Field(..., ge=0, description="Payment amount")
    date: str = Field(..., description="Payment date")

    @field_validator("amount", mode="before")
    @classmethod
    def clean_amount(cls, value):

        if value is None:
            return 0

        if isinstance(value, str):

            value = (
                value.replace("$", "")
                .replace(",", "")
                .strip()
            )

            if value == "":
                return 0

        return float(value)


class ExtractedData(PaymentBase):
    """
    Model for a single payment document.
    """
    pass


class Payment(PaymentBase):
    """
    Model for one payment in a payment registry.
    """
    pass


class PaymentRegistry(BaseModel):
    """
    Model for documents containing multiple payments.
    """

    payments: list[Payment]