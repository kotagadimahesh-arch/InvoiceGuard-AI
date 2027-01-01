# InvoiceGuard AI

### Smart Invoice Verification System

InvoiceGuard AI is a Python-based application that verifies PDF invoices and identifies possible errors before payment.

## Features

- Upload PDF invoices.
- Extract vendor name and invoice number.
- Extract invoice date and due date.
- Extract total invoice amount.
- Validate subtotal + GST against the total amount.
- Detect duplicate invoice numbers using SQLite.
- Flag missing information and amount mismatches for manual review.

## Technologies Used

- Python
- Streamlit
- PyMuPDF
- Regular Expressions
- SQLite

## Installation

1. Clone the repository:

   `git clone https://github.com/kotagadimahesh-arch/InvoiceGuard-AI.git`

2. Open the project folder.

3. Install dependencies:

   `pip install streamlit pymupdf pandas`

4. Run the application:

   `python -m streamlit run app.py`

5. Open the local URL shown in the terminal.

## Verification

The application was tested with scenarios including:

- New invoice verification.
- Duplicate invoice detection.
- Invoice amount mismatch.
- Missing due date.
- Different vendor name.

## Limitations

- The current extraction logic uses regular expressions and supports specific invoice layouts.
- Different PDF formats may require additional extraction rules.
- Unclear or incomplete invoices should be reviewed manually.

## Future Improvements

- Support multiple invoice layouts.
- Improve extraction accuracy.
- Add more test invoices.
- Generate detailed verification reports.

## Author

Kotagadi Mahesh
