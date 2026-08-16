from PyPDF2 import PdfReader, PdfWriter


target_pdf = input("Enter the name of the PDF to split:")

reader = PdfReader(target_pdf)
total_pages = len(reader.pages)
print(f"Found {total_pages} pages. Starting the split...")


for i in range(total_pages):
    # Create a fresh, empty mini-binder for this specific page
    writer = PdfWriter()
    
    # Extract the current page from the original book
    current_page = reader.pages[i]
    
    # Clip that page into our new mini-binder
    writer.add_page(current_page)
    
    # 4. Save the mini-binder as a new file (e.g., page_1.pdf, page_2.pdf)
    output_filename = f"page_{i + 1}.pdf"
    writer.write(output_filename)
    writer.close()

print("Splitting complete! Check your folder.")