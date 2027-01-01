# InvoiceGuard AI – Questions and Assumptions

## Assumptions

1. The uploaded invoice is a PDF file.
2. The PDF contains readable text that can be extracted.
3. Invoice numbers are expected to be unique.
4. Vendor names, invoice dates, due dates, subtotal, GST, and total are extracted using pattern matching.
5. The current prototype supports specific invoice layouts.
6. GST is treated as an additional amount added to the subtotal.
7. Missing information or amount mismatches require manual review.
8. SQLite is used to store previously processed invoice numbers for duplicate detection.

## Questions Considered

1. What should happen if an invoice number is missing?
   - The invoice should not be approved automatically and should be reviewed manually.

2. What should happen if the invoice total does not match subtotal plus GST?
   - The application should flag an amount mismatch.

3. What should happen if an invoice is uploaded again?
   - The application should detect the duplicate invoice number.

4. What should happen if the PDF contains an unsupported layout?
   - The extraction result may be incomplete and should be reviewed manually.

## Future Improvements

- Support different invoice formats.
- Improve text extraction accuracy.
- Validate invoice dates and line items.
- Add more test cases, including scanned PDFs.
- Generate downloadable verification reports.
