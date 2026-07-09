import csv
import os
from datetime import datetime

LOG_DIR = "logs"
LOG_FILE = os.path.join(LOG_DIR, "pipeline_logs.csv")


# ==========================================
# Create log directory if it doesn't exist
# ==========================================
os.makedirs(LOG_DIR, exist_ok=True)


# ==========================================
# Create CSV file with headers
# ==========================================
if not os.path.exists(LOG_FILE):

    with open(LOG_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Timestamp",
            "Status",
            "Attempts",
            "Input Tokens",
            "Output Tokens",
            "Total Tokens",
            "Elapsed Time (seconds)"
        ])


# ==========================================
# Log Pipeline Execution
# ==========================================
def log_pipeline(
    status,
    attempts,
    input_tokens,
    output_tokens,
    elapsed_time
):
    """
    Logs every pipeline execution to CSV.
    """

    total_tokens = input_tokens + output_tokens

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            status,
            attempts,
            input_tokens,
            output_tokens,
            round(elapsed_time, 2)
        ])