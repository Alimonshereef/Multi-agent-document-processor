from ollama import chat


def extract_info(document, document_type):
    """
    Extract payment information.
    """

    if document_type == "payment_registry":

        prompt = f"""
Extract ALL payment records.

Return ONLY valid JSON.

Format:

{{
    "payments":[
        {{
            "name":"",
            "amount":0,
            "date":""
        }}
    ]
}}

Rules:
- Extract every payment.
- Amount must be numeric.
- No currency symbols.
- Return ONLY JSON.

DOCUMENT:
{document}
"""

    else:

        prompt = f"""
Extract ONE payment.

Return ONLY valid JSON.

Format:

{{
    "name":"",
    "amount":0,
    "date":""
}}

Rules:
- Amount must be numeric.
- No currency symbols.
- Return ONLY JSON.

DOCUMENT:
{document}
"""

    response = chat(
        model="mistral:7b-instruct-q3_K_M",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    content = response["message"]["content"].strip()

    print("\nRAW EXTRACTOR OUTPUT:")
    print(content)

    return content