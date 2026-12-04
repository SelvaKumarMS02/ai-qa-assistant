import streamlit as st
from llm_config import llm
from generator import generate_testcases
from utils import generate_requirement_id
from exporter import export_testcases
from document_parser import (
	read_docx,
	read_pdf,
	read_txt
)

#importing Crew
from crews.qa_crew import run_qa_crew



st.title("QA AI Testcase Scripting Agent")

#========================================= 
#reading uploaded Document
#=========================================

uploaded_file = st.file_uploader(
	"Upload Requirement Document",
	type=["docx", "pdf","txt"]
)

requirement = ""

if uploaded_file is not None:

	filename = uploaded_file.name.lower()


	if filename.endswith(".docx"):
		requirement = read_docx(uploaded_file)

	elif filename.endswith(".pdf"):
		requirement = read_pdf(uploaded_file)

	elif filename.endswith(".txt"):
		requirement = read_txt(uploaded_file)


#========================================= 
#Displaying in the requirement text area
#=========================================
st.text_area(
	"Extracted Requirement",
	requirement,
	height = 300
)

if st.button("Generate"):
	#req_id = generate_requirement_id()
	#result = generate_testcases(
	#		requirement,
	#		req_id
	#	)
	#st.success(f"Requirement ID: {req_id}")
	#st.json(result)
	#excel_file = export_testcases(result)
	
	#Playwright Block
	result = run_qa_crew(requirement)
	
	st.write(result)	
	#End of Playwright Block



	with open(excel_file,"rb") as file:

	  st.download_button(
		label="Download Excel",
		data = file,
		file_name = excel_file,
		mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
	  )

	