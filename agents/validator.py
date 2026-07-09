def validate_data(data):
    """
    Validator Agent

    Performs business validation after Pydantic validation.

    Pydantic already validates:
    - Schema
    - Required fields
    - Data types
    - Numeric constraints

    This validator checks business rules only.

    Returns:
        dict: {
            "valid": bool,
            "errors": list
        }
    """

    errors = []

    def validate_payment(payment, index=None):
        """
        Validate a single payment record.
        """

        prefix = f"Payment {index}: " if index is not None else ""

        # Validate name
        if not payment.name.strip():
            errors.append(f"{prefix}Name cannot be empty.")

        # Validate amount
        if payment.amount <= 0:
            errors.append(f"{prefix}Amount must be greater than zero.")

        # Validate date
        if not payment.date.strip():
            errors.append(f"{prefix}Date cannot be empty.")

    # ==========================================
    # Payment Registry Validation
    # ==========================================

    if hasattr(data, "payments"):

        for index, payment in enumerate(data.payments, start=1):
            validate_payment(payment, index)

    # ==========================================
    # Single Payment Validation
    # ==========================================

    else:

        validate_payment(data)

    return {
        "valid": len(errors) == 0,
        "errors": errors
    }