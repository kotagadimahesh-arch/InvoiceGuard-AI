# InvoiceGuard AI – Verification Log

## Test Environment
- Operating System: Windows 11
- Python: 3.14.10
- Framework: Streamlit
- Database: SQLite

## Test Cases

| Test | Scenario | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | New invoice | INV-1001 | Verification Passed | NEW INVOICE – Verification Passed | PASS |
| 2 | Duplicate invoice | INV-1001 uploaded again | Duplicate detected | DUPLICATE INVOICE – Manual Review Required | PASS |
| 3 | Amount mismatch | INV-1002 | Manual Review | Amount MISMATCH – Manual Review Required | PASS |
| 4 | Missing due date | INV-1003 | Manual Review | Due Date Not Found – Manual Review Required | PASS |
| 5 | Different vendor | INV-1004 | Vendor extracted correctly | Sunrise Office Solutions Pvt Ltd – Verification Passed | PASS |
| 6 | Messy invoice layout | INV-1005 | Extract details and validate amount | SUNRISE OFFICE SOLUTIONS PVT LTD – Amount MATCH – NEW INVOICE | PASS |
## Test Observations

1. The application successfully extracted invoice details from the sample PDFs.
2. Duplicate invoice numbers were detected using SQLite.
3. Incorrect invoice totals were flagged for manual review.
4. Missing due dates were identified.
5. Vendor extraction was improved to support another sample vendor name.

## Conclusion

The five test scenarios were completed successfully after correcting the vendor extraction pattern. The application is a prototype and requires additional testing with different invoice layouts before production use.
| 6 | Messy invoice layout | INV-1005 | Extract details and validate amount | Vendor extracted, Amount MATCH, NEW INVOICE | PASS |
