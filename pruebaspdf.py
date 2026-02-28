# ============================================================

#  Ejemplos completos de PyPDF2 (versión 3.x)

#  Autor: Fran Márquez

# ============================================================



from PyPDF2 import PdfReader, PdfWriter, PdfMerger



# ------------------------------------------------------------

# 1. Unir dos PDFs

# ------------------------------------------------------------

merger = PdfMerger()

merger.append("archivo1.pdf")

merger.append("archivo2.pdf")

merger.write("unido.pdf")

merger.close()



# ------------------------------------------------------------

# 2. Unir múltiples PDFs desde una lista

# ------------------------------------------------------------

archivos = ["a.pdf", "b.pdf", "c.pdf"]

merger = PdfMerger()

for archivo in archivos:

    merger.append(archivo)

merger.write("todos_unidos.pdf")

merger.close()



# ------------------------------------------------------------

# 3. Dividir un PDF página por página

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

for i, page in enumerate(reader.pages):

    writer = PdfWriter()

    writer.add_page(page)

    with open(f"pagina_{i+1}.pdf", "wb") as f:

        writer.write(f)



# ------------------------------------------------------------

# 4. Extraer una página específica

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

writer.add_page(reader.pages[4])  # página 5

with open("pagina_5.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 5. Extraer texto de un PDF

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

todo_el_texto = ""

for page in reader.pages:

    todo_el_texto += page.extract_text()

print(todo_el_texto)



# ------------------------------------------------------------

# 6. Buscar texto dentro del PDF

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

buscado = "factura"

for i, page in enumerate(reader.pages):

    if buscado.lower() in page.extract_text().lower():

        print(f"Texto encontrado en la página {i+1}")



# ------------------------------------------------------------

# 7. Rotar una página

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

page = reader.pages[0]

page.rotate(90)

writer.add_page(page)

with open("rotado.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 8. Crear un PDF con una página en blanco

# ------------------------------------------------------------

writer = PdfWriter()

writer.add_blank_page(width=595, height=842)  # tamaño A4

with open("blanco.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 9. Copiar páginas seleccionadas

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

paginas = [0, 2, 4]

for p in paginas:

    writer.add_page(reader.pages[p])

with open("seleccion.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 10. Añadir metadatos

# ------------------------------------------------------------

reader = PdfReader("original.pdf")

writer = PdfWriter()

for page in reader.pages:

    writer.add_page(page)

writer.add_metadata({

    "/Author": "Fran Marquez",

    "/Title": "Documento Modificado"

})

with open("con_metadatos.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 11. Proteger un PDF con contraseña

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

for page in reader.pages:

    writer.add_page(page)

writer.encrypt("1234")

with open("protegido.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 12. Quitar contraseña de un PDF (si la conoces)

# ------------------------------------------------------------

reader = PdfReader("seguro.pdf")

reader.decrypt("1234")

writer = PdfWriter()

for page in reader.pages:

    writer.add_page(page)

with open("sin_password.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 13. Eliminar una página del PDF

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

for i, page in enumerate(reader.pages):

    if i != 2:  # elimina página 3

        writer.add_page(page)

with open("sin_pagina_3.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 14. Extraer el texto de una sola página

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

texto_pagina_1 = reader.pages[0].extract_text()

print(texto_pagina_1)



# ------------------------------------------------------------

# 15. Contar cuántas páginas tiene un PDF

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

print(f"El PDF tiene {len(reader.pages)} páginas.")



# ------------------------------------------------------------

# 16. Fusionar solo un rango de páginas

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

for i in range(2, 6):  # páginas 3 a 6

    writer.add_page(reader.pages[i])

with open("rango.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 17. Convertir todas las páginas a vertical (eliminar rotación)

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

writer = PdfWriter()

for page in reader.pages:

    page.rotate(0)

    writer.add_page(page)

with open("enderezado.pdf", "wb") as f:

    writer.write(f)



# ------------------------------------------------------------

# 18. Añadir una marca de agua a cada página

# ------------------------------------------------------------

base = PdfReader("documento.pdf")

wm = PdfReader("marca_agua.pdf")

marca = wm.pages[0]



writer = PdfWriter()

for page in base.pages:

    page.merge_page(marca)

    writer.add_page(page)

with open("con_marca.pdf", "wb") as f:

    writer.write(f)

#crear un pdf de una imagen



from reportlab.pdfgen import canvas

from reportlab.lib.pagesizes import A4



def crear_pdf_marca(imagen, salida):

    c = canvas.Canvas(salida, pagesize=A4)

    c.drawImage(imagen, 150, 400, width=200, height=200, mask='auto')

    c.save()



crear_pdf_marca("logo.png", "marca_agua.pdf")

# ------------------------------------------------------------

# 19. Extraer imágenes (si son objetos XObject)

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

for i, page in enumerate(reader.pages):

    if "/XObject" in page["/Resources"]:

        xobjects = page["/Resources"]["/XObject"]

        for obj in xobjects:

            xobj = xobjects[obj]

            if xobj["/Subtype"] == "/Image":

                datos = xobj.get_data()

                with open(f"img_{i}.jpg", "wb") as img:

                    img.write(datos)



# ------------------------------------------------------------

# 20. Insertar una página dentro de un PDF existente

# ------------------------------------------------------------

reader = PdfReader("documento.pdf")

insertar = PdfReader("pagina_nueva.pdf")



writer = PdfWriter()

writer.add_page(insertar.pages[0])  # insertar primero

for page in reader.pages:

    writer.add_page(page)



with open("con_insercion.pdf", "wb") as f:

    writer.write(f)



# ============================================================

# FIN DEL DOCUMENTO

# ============================================================