import streamlit as st
import fitz
import re
import sqlite3

st.title("InvoiceGuard AI")
st.subheader("Smart Invoice Verification System")

conn = sqlite3.connect("invoices.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS invoices (
    invoice_number TEXT PRIMARY KEY,
    vendor TEXT,
    total REAL
)
""")
conn.commit()

uploaded_file = st.file_uploader("Upload Invoice PDF", type=["pdf"])

if uploaded_file:
    pdf_bytes = uploaded_file.read()
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    text = ""
    for page in pdf:
        text += page.get_text()

    normalized = re.sub(r"\s+", " ", text)

    vendor = re.search(
    r"(?m)^([A-Z][A-Za-z0-9 &.,'-]+(?:Pvt Ltd|Private Limited|Solutions))\s*$",
    text
)
    invoice = re.search(
        r"Invoice Number:\s*(.+?)(?=\s+Invoice Date:)",
        normalized, re.I
    )
    invoice_date = re.search(
        r"Invoice Date:\s*(\d{2}-\d{2}-\d{4})",
        normalized, re.I
    )
    due_date = re.search(
        r"Due Date:\s*(\d{2}-\d{2}-\d{4})",
        normalized, re.I
    )
    total = re.search(
        r"Total\s+Rs\.\s*([\d,]+\.\d{2})",
        normalized, re.I
    )

    st.subheader("Extracted Invoice Details")

    vendor_name = vendor.group(0) if vendor else "Not found"
    invoice_number = invoice.group(1).strip() if invoice else "Not found"

    st.write("Vendor Name:", vendor_name)
    st.write("Invoice Number:", invoice_number)
    st.write("Invoice Date:", invoice_date.group(1) if invoice_date else "Not found")
    st.write("Due Date:", due_date.group(1) if due_date else "Not found")
    st.write("Total Amount:", total.group(1) if total else "Not found")

    st.subheader("Amount Validation")

    subtotal = re.search(
        r"Office Supplies\s+1\s+Rs\.\s*([\d,]+\.\d{2})",
        normalized, re.I
    )
    gst = re.search(
        r"GST\s+-\s+-\s+Rs\.\s*([\d,]+\.\d{2})",
        normalized, re.I
    )

    valid_amount = False

    if subtotal and gst and total:
        subtotal_value = float(subtotal.group(1).replace(",", ""))
        gst_value = float(gst.group(1).replace(",", ""))
        total_value = float(total.group(1).replace(",", ""))

        expected_total = subtotal_value + gst_value

        st.write("Subtotal: ₹", subtotal_value)
        st.write("GST: ₹", gst_value)
        st.write("Expected Total: ₹", expected_total)

        if abs(expected_total - total_value) < 0.01:
            st.success("Amount MATCH - Validation Passed")
            valid_amount = True
        else:
            st.error("Amount MISMATCH - Manual Review Required")
    else:
        st.warning("Amount details missing - Manual Review Required")

    st.subheader("Duplicate Invoice Check")

    if invoice_number != "Not found":
        cursor.execute(
            "SELECT invoice_number FROM invoices WHERE invoice_number = ?",
            (invoice_number,)
        )
        existing = cursor.fetchone()

        if existing:
            st.error("DUPLICATE INVOICE - Manual Review Required")
        elif valid_amount and vendor and invoice_date and due_date:
            cursor.execute(
                "INSERT INTO invoices VALUES (?, ?, ?)",
                (invoice_number, vendor_name, total_value)
            )
            conn.commit()
            st.success("NEW INVOICE - Verification Passed")
        else:
            st.warning("Manual Review Required")

    st.subheader("Extracted PDF Text")
    st.text_area("PDF Content", text, height=200)

conn.close()