def summarize(data):
    """
    Summarizer Agent

    Generates a human-readable summary for:
    - Single Payment
    - Payment Registry

    Returns:
        str: Formatted summary.
    """

    # ==========================================
    # Single Payment Summary
    # ==========================================

    if hasattr(data, "name"):

        return (
            "Payment Summary\n"
            "====================\n\n"
            f"Name   : {data.name}\n"
            f"Amount : ${data.amount:.2f}\n"
            f"Date   : {data.date}"
        )

    # ==========================================
    # Payment Registry Summary
    # ==========================================

    total_payments = len(data.payments)
    total_amount = sum(payment.amount for payment in data.payments)

    lines = [
        "Payment Registry Summary",
        "========================",
        "",
        f"Total Payments : {total_payments}",
        f"Total Amount   : ${total_amount:.2f}",
        "",
        "Payment Details",
        "-" * 45
    ]

    for index, payment in enumerate(data.payments, start=1):

        lines.extend([
            f"Payment #{index}",
            f"Name   : {payment.name}",
            f"Amount : ${payment.amount:.2f}",
            f"Date   : {payment.date}",
            "-" * 45
        ])

    return "\n".join(lines)