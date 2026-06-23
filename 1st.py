from PyPDF2 import PdfWriter

# merger = PdfWriter()
pdfs = []
n = int(input("Enter your number : "))
for i in range(0,n):
    name = input(f"Enter the name of pdf{i+1} : ")
    pdfs.append(name)
for i in pdfs:
#     merger.append(i)
# merger.write("merged-pdf.pdf")
# merger.close()
    PdfWriter().append(i)
    PdfWriter().write("merged-pdf.pdf")
    PdfWriter().close()
