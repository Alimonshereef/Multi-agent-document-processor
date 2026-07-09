import json
import re
import time

from pydantic import ValidationError

from agents.classifier import classify_document
from agents.extractor import extract_info
from agents.validator import validate_data
from agents.summarizer import summarize

from models import ExtractedData, PaymentRegistry
from logger import log_pipeline
from token_counter import count_tokens


MAX_RETRIES = 3


def process_document(document):
    """
    Supervisor Agent

    Workflow
    --------
    1. Classify document
    2. Route to Extractor Agent
    3. Retry extraction if needed
    4. Validate using Pydantic
    5. Business validation
    6. Summarize
    7. Log pipeline
    """

    print("Supervisor: Starting workflow")

    start_time = time.time()

    input_tokens = count_tokens(document)
    output_tokens = 0

    # ==========================================
    # Step 1 - Classification
    # ==========================================

    document_type = classify_document(document)

    print(f"\nDocument Type: {document_type}")

    if document_type == "payment_registry":

        print("Using Payment Registry Extractor")

        model = PaymentRegistry

    else:

        print("Using Single Payment Extractor")

        model = ExtractedData

    # ==========================================
    # Step 2 - Extraction with Retry
    # ==========================================

    validated = None

    for attempt in range(1, MAX_RETRIES + 1):

        print(f"\nAttempt {attempt} of {MAX_RETRIES}")

        try:

            raw_output = extract_info(document, document_type)

        except Exception as e:

            print(f"❌ Extractor Error: {e}")

            time.sleep(1)

            continue

        if not raw_output.strip():

            print("❌ Empty response received. Retrying...")

            time.sleep(1)

            continue

        output_tokens = count_tokens(raw_output)

        print("\nRAW EXTRACTOR OUTPUT:")
        print(raw_output)

        # ------------------------------------------
        # Clean LLM Output
        # ------------------------------------------

        cleaned = re.sub(r"```(?:json)?|```", "", raw_output)
        cleaned = cleaned.replace("\\_", "_").strip()

        # ------------------------------------------
        # JSON Parsing
        # ------------------------------------------

        try:

            extracted = json.loads(cleaned)

        except json.JSONDecodeError:

            print("❌ Invalid JSON. Retrying...")

            time.sleep(1)

            continue

        # ------------------------------------------
        # Pydantic Validation
        # ------------------------------------------

        try:

            validated = model(**extracted)

            break

        except ValidationError as e:

            print("❌ Validation Failed")

            print(e)

            time.sleep(1)

    # ==========================================
    # Extraction Failed
    # ==========================================

    if validated is None:

        elapsed = time.time() - start_time

        try:

            log_pipeline(
                status="failed",
                attempts=MAX_RETRIES,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                elapsed_time=elapsed
            )

        except Exception:

            pass

        return {
            "status": "failed",
            "reason": f"Failed to extract valid structured data after {MAX_RETRIES} attempts."
        }

    # ==========================================
    # Business Validation
    # ==========================================

    validation = validate_data(validated)

    if not validation["valid"]:

        elapsed = time.time() - start_time

        try:

            log_pipeline(
                status="failed",
                attempts=attempt,
                input_tokens=input_tokens,
                output_tokens=output_tokens,
                elapsed_time=elapsed
            )

        except Exception:

            pass

        return {
            "status": "failed",
            "reason": "Business validation failed.",
            "errors": validation["errors"]
        }

    # ==========================================
    # Summarization
    # ==========================================

    summary = summarize(validated)

    # ==========================================
    # Logging
    # ==========================================

    elapsed = time.time() - start_time

    try:

        log_pipeline(
            status="success",
            attempts=attempt,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            elapsed_time=elapsed
        )

    except Exception:

        pass

    # ==========================================
    # Final Response
    # ==========================================

    return {
        "status": "success",
        "document_type": document_type,
        "data": validated.model_dump(),
        "summary": summary,
        "token_stats": {
            "input_tokens": input_tokens,
            "output_tokens": output_tokens
           
        }
    }