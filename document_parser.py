from docx import Document
from pypdf import PdfReader

#===================
#Reading Word File
#===================
text = ""
def read_docx(file):

	doc = Document(file)

	text = []

	#Paragraph
	for para in doc.paragraphs:
		if para.text.strip():
			text.append(para.text)

	#Tables
	for table in doc.tables:
		for row in table.rows:
			for cell in row.cells:
				if cell.text.strip():
					text.append(cell.text)

	return "\n".join(text)


	#test = "\n".join(
	#	paragraph.text
	#	for paragraph in doc.paragraphs
	#)
	#return text

#===================
#Reading PDF File
#===================
def read_pdf(file):
	reader = PdfReader(file)

	text = ""
	
	for page in reader.pages:
		text += page.extract_text()

	return text

#===================
#Reading text File
#===================

def read_txt(file):

	return file.read().decode("utf-8")

	
	