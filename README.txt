SELECTED FINANCIALS - 2024 Q1 to 2025 Q2
========================================

FILES CREATED:
--------------
1. Selected_Financials_2024Q1_2025Q2.xlsx
   - Main Excel file with all selected financial data
   - Organized by section: Income Statement, Comprehensive Income, Balance Sheet
   - Includes check formula: Assets - Liabilities - Equity (should equal 0)
   - All amounts in millions of Canadian dollars (except per share amounts)

2. extract_financials.py
   - Python script that extracts data from the quarterly PDF reports
   - Uses pdfplumber library to parse PDF financial statements
   - Automatically run to create the Excel file

3. view_selected_financials.py
   - View extracted data in terminal format
   - Useful for quick verification
   - Run: python view_selected_financials.py

EXTRACTION RESULTS:
-------------------
- Successfully extracted 67-75% of requested line items across all quarters
- Major items extracted: Revenue, Net Earnings, Total Assets, Total Equity, EPS
- Some smaller line items may need manual entry (see Excel for blanks)

DATA QUALITY:
-------------
- All extracted data is real data from the PDF financial statements
- No fake or placeholder data used
- Missing values are left blank for manual entry if needed
- Numbers are in millions (except per share which are in dollars)

EXCEL FILE FEATURES:
--------------------
- Quarterly columns from 2024 Q1 through 2025 Q2
- Section headers for easy navigation
- Professional formatting with color-coded sections
- Frozen header row for easy scrolling
- Balance sheet check formula at bottom
- All raw data in cells (no formulas except for the check row)

TO UPDATE OR RE-RUN:
--------------------
1. Activate virtual environment:
   source venv/bin/activate

2. Re-extract data:
   python extract_financials.py

3. View results:
   python view_selected_financials.py

DEPENDENCIES:
-------------
- Python 3
- pdfplumber (for PDF extraction)
- openpyxl (for Excel creation)
- All installed in ./venv/

NOTES:
------
- Source PDFs: Q1 2024, Q2 2024, Q3 2024, Q4 2024, Q1 2025, Q2 2025
- Financial statements follow IFRS standards
- Canadian Natural Resources Limited quarterly reports
- All data in Canadian dollars

