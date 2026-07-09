import re


def classify_document(document):
    """
    Rule-based Classifier Agent

    Returns:
    - single_payment
    - payment_registry
    """

    document = document.lower()

    # Obvious table keywords
    table_keywords = [
        "sl no",
        "serial",
        "ledger",
        "payment register",
        "payment registry",
        "transaction report",
        "settlement report",
        "amount paid",
        "date paid"
    ]

    for keyword in table_keywords:
        if keyword in document:
            print("\nRule-Based Classifier: payment_registry")
            return "payment_registry"

    # Count currency amounts
    amounts = re.findall(
        r"(?:₹|\$)?\s*\d+(?:,\d{3})*(?:\.\d{2})?",
        document
    )

    if len(amounts) > 1:
        print("\nRule-Based Classifier: payment_registry")
        return "payment_registry"

    print("\nRule-Based Classifier: single_payment")
    return "single_payment"