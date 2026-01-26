import os
import fitz  # PyMuPDF

def create_project_structure():
    """Creates the required folder structure."""
    base_dir = os.getcwd()
    paths = [
        "input",
        "output",
        "temp/images",
        "temp/audio"
    ]
    
    for path in paths:
        full_path = os.path.join(base_dir, path)
        os.makedirs(full_path, exist_ok=True)
        print(f"Created or verified directory: {full_path}")

def process_pdf():
    """
    Looks for a PDF in 'input', converts pages to 300 DPI images,
    and extracts text into a dictionary.
    """
    base_dir = os.getcwd()
    input_dir = os.path.join(base_dir, "input")
    images_dir = os.path.join(base_dir, "temp/images")
    
    # Find list of PDFs in input directory
    try:
        pdf_files = [f for f in os.listdir(input_dir) if f.lower().endswith(".pdf")]
    except FileNotFoundError:
        print("Input directory not found. Please run the directory creation step first.")
        return

    if not pdf_files:
        print("No PDF files found in /input. Please add a PDF file.")
        return

    # Take the first PDF found
    pdf_path = os.path.join(input_dir, pdf_files[0])
    print(f"Processing PDF: {pdf_path}")
    
    try:
        doc = fitz.open(pdf_path)
    except Exception as e:
        print(f"Failed to open PDF: {e}")
        return

    text_by_page = {}
    
    # 300 DPI calculation: 300 / 72 (default PDF DPI) = 4.166...
    zoom_matrix = fitz.Matrix(300/72, 300/72)

    for page_num, page in enumerate(doc):
        # 1 - indexed page number for user friendliness in keys/filenames
        page_key = page_num + 1
        
        # Generate 300 DPI Image
        pix = page.get_pixmap(matrix=zoom_matrix)
        image_filename = f"page_{page_key:03d}.png"
        image_path = os.path.join(images_dir, image_filename)
        pix.save(image_path)
        
        # Extract Text
        text = page.get_text()
        text_by_page[page_key] = text
        
        print(f"Page {page_key}: Saved image to {image_filename} & extracted {len(text)} characters.")

    doc.close()
    
    print("\nProcessing Complete.")
    return text_by_page

if __name__ == "__main__":
    create_project_structure()
    extracted_data = process_pdf()
    
    if extracted_data:
        print("\nExtracted Data (keys = page numbers):")
        print(list(extracted_data.keys()))
