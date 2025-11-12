#!/usr/bin/env python3
"""
Convert key financial statement pages from PDFs to PNG images.
Then these images can be read visually for accurate data extraction.
"""

import pdfplumber
from pdf2image import convert_from_path
from pathlib import Path
import re

QUARTERS = {
    '2024_Q1': 'Q1 2024 Interim Report.pdf',
    '2024_Q2': 'Q2 2024 Interim Report.pdf',
    '2024_Q3': 'Q3 2024 Interim Report.pdf',
    '2024_Q4': 'Q4 2024 Interim Report.pdf',
    '2025_Q1': 'Q125 Interim Report.pdf',
    '2025_Q2': 'Q2 2025 Interim Report.pdf',
}


def find_statement_pages(pdf_path):
    """Find the page numbers for key financial statements."""
    pages = {}
    
    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages):
            text = page.extract_text() or ""
            text_lower = text.lower()
            
            # Check if it's an actual statement page (has many numbers)
            if "consolidated statements of earnings" in text_lower:
                numbers = re.findall(r'\d{1,3}(?:,\d{3})+', text)
                if len(numbers) >= 10:
                    pages['income_statement'] = page_num + 1  # pdf2image uses 1-based
                    print(f"    Income Statement: page {page_num + 1}")
            
            if "consolidated balance sheets" in text_lower:
                numbers = re.findall(r'\d{1,3}(?:,\d{3})+', text)
                if len(numbers) >= 10:
                    pages['balance_sheet'] = page_num + 1
                    print(f"    Balance Sheet: page {page_num + 1}")
            
            if "consolidated statements of cash flows" in text_lower:
                numbers = re.findall(r'\d{1,3}(?:,\d{3})+', text)
                if len(numbers) >= 10:
                    pages['cash_flow'] = page_num + 1
                    print(f"    Cash Flow: page {page_num + 1}")
    
    return pages


def convert_pdf_pages_to_images(pdf_path, pages_dict, quarter_name, output_dir):
    """Convert specific PDF pages to PNG images."""
    pdf_path = Path(pdf_path)
    
    if not pdf_path.exists():
        print(f"  ⚠ PDF not found: {pdf_path}")
        return
    
    created_images = []
    
    for statement_type, page_num in pages_dict.items():
        try:
            print(f"    Converting {statement_type} (page {page_num})...")
            
            # Convert single page to image
            images = convert_from_path(
                pdf_path,
                first_page=page_num,
                last_page=page_num,
                dpi=200,  # High quality
                fmt='png'
            )
            
            if images:
                # Save the image
                output_filename = f"{quarter_name}_{statement_type}.png"
                output_path = output_dir / output_filename
                images[0].save(output_path, 'PNG')
                created_images.append(output_filename)
                print(f"      ✓ Saved: {output_filename}")
        
        except Exception as e:
            print(f"      ✗ Error: {e}")
    
    return created_images


def main():
    """Main function to convert all PDFs to images."""
    base_path = Path(__file__).parent
    
    # Create output directory for images
    output_dir = base_path / "financial_statement_images"
    output_dir.mkdir(exist_ok=True)
    
    print("="*80)
    print("CONVERTING PDF PAGES TO PNG IMAGES")
    print("="*80)
    print(f"\nOutput directory: {output_dir}")
    print()
    
    all_images = []
    
    for quarter, filename in QUARTERS.items():
        pdf_path = base_path / filename
        
        if not pdf_path.exists():
            print(f"⚠ Skipping {quarter}: {filename} not found")
            continue
        
        print(f"Processing {quarter}...")
        
        # Find key pages
        pages_dict = find_statement_pages(pdf_path)
        
        if not pages_dict:
            print("  ⚠ No financial statement pages found")
            continue
        
        # Convert to images
        images = convert_pdf_pages_to_images(pdf_path, pages_dict, quarter, output_dir)
        all_images.extend(images)
        print()
    
    print("="*80)
    print("✓ CONVERSION COMPLETE")
    print("="*80)
    print(f"\nTotal images created: {len(all_images)}")
    print(f"Location: {output_dir}")
    print()
    print("NEXT STEPS:")
    print("1. Review the PNG images in the folder")
    print("2. I can now read these images directly to extract financial data")
    print("3. Or you can provide specific images for me to analyze")
    print()
    print("Image naming format: YYYY_QX_statement_type.png")
    print("Example: 2024_Q2_income_statement.png")
    print("="*80)


if __name__ == "__main__":
    main()


