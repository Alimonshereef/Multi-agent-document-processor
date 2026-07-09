import json
import pandas as pd
import streamlit as st
from pypdf import PdfReader

from agents.supervisor import process_document

st.set_page_config(
    page_title="Multi-Agent Document Processor",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Multi-Agent Document Processing System")

# =====================================================
# Upload Section
# =====================================================

uploaded_file = st.file_uploader(
    "📂 Upload a Text or PDF Document",
    type=["txt", "pdf"]
)

document = ""

if uploaded_file is not None:

    if uploaded_file.type == "text/plain":

        document = uploaded_file.read().decode("utf-8")

        st.success("✅ Text file uploaded successfully.")

    elif uploaded_file.type == "application/pdf":

        try:

            reader = PdfReader(uploaded_file)

            for page in reader.pages:

                text = page.extract_text()

                if text:
                    document += text + "\n"

            st.success("✅ PDF uploaded successfully.")

        except Exception as e:

            st.error(f"Unable to read PDF: {e}")

else:

    document = st.text_area(
        "Or paste your document here",
        height=220,
        placeholder="Example:\nJohn Doe paid ₹5000 on 5 July 2026."
    )

# =====================================================
# Preview
# =====================================================

if document.strip():

    with st.expander("📄 Document Preview"):

        st.text(document[:3000])

# =====================================================
# Process Button
# =====================================================

if st.button("🚀 Process Document", width="stretch"):

    if document.strip() == "":

        st.warning("Please enter a document.")

    else:

        with st.spinner("Processing document..."):

            result = process_document(document)

        st.divider()

        # =====================================================
        # Status
        # =====================================================

        if result["status"] == "success":

            st.success("✅ Processing Completed Successfully")

        else:

            st.error("❌ Processing Failed")

        st.subheader("Status")
        st.write(result["status"])

        # =====================================================
        # Document Type
        # =====================================================

        if "document_type" in result:

            st.subheader("📄 Document Type")

            if result["document_type"] == "single_payment":

                st.success("Single Payment")

            elif result["document_type"] == "payment_registry":

                st.success("Payment Registry")

        # =====================================================
        # Extracted Data
        # =====================================================

        if "data" in result:

            st.subheader("📋 Extracted Data")

            if "payments" in result["data"]:

                df = pd.DataFrame(result["data"]["payments"])

                st.dataframe(
                    df,
                    width="stretch",
                    hide_index=True
                )

                total_amount = df["amount"].sum()

                col1, col2 = st.columns(2)

                col1.metric(
                    "Total Payments",
                    len(df)
                )

                col2.metric(
                    "Total Amount",
                    f"${total_amount:,.2f}"
                )

            else:

                st.json(result["data"])

        # =====================================================
        # Summary
        # =====================================================

        if "summary" in result:

            st.subheader("📝 Summary")

            st.info(result["summary"])

            st.download_button(
                "📥 Download Summary",
                result["summary"],
                file_name="summary.txt",
                mime="text/plain"
            )

        # =====================================================
        # Download JSON
        # =====================================================

        if "data" in result:

            st.download_button(
                "📥 Download Extracted JSON",
                json.dumps(result["data"], indent=4),
                file_name="extracted_data.json",
                mime="application/json"
            )

        # =====================================================
        # Token Statistics
        # =====================================================

        if "token_stats" in result:

            st.subheader("📊 Token Statistics")

            c1, c2 = st.columns(2)

            c1.metric(
                "Input Tokens",
                result["token_stats"]["input_tokens"]
            )

            c2.metric(
                "Output Tokens",
                result["token_stats"]["output_tokens"]
            )

           
        # =====================================================
        # Errors
        # =====================================================

        if "reason" in result:

            st.error(result["reason"])

        if "errors" in result:

            st.error(result["errors"])

# =====================================================
# Pipeline Logs
# =====================================================

st.divider()

st.subheader("📁 Pipeline Logs")

try:

    df = pd.read_csv("logs/pipeline_logs.csv")

    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )

    st.download_button(
        "📥 Download Logs",
        df.to_csv(index=False),
        file_name="pipeline_logs.csv",
        mime="text/csv"
    )

except FileNotFoundError:

    st.info("No logs found yet.")

except Exception as e:

    st.error(f"Unable to load logs: {e}")