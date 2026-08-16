from PyPDF2 import PdfReader, PdfWriter


target_pdf = input("Enter the name of the PDF to split:")

reader = PdfReader(target_pdf)
total_pages = len(reader.pages)
print(f"Found {total_pages} pages. Starting the split...")


for i in range(total_pages):
    
    writer = PdfWriter()
    
  
    current_page = reader.pages[i]
    
   
    writer.add_page(current_page)
    
   
    output_filename = f"page_{i + 1}.pdf"
    writer.write(output_filename)
    writer.close()

print("Splitting complete! Check your folder.")
