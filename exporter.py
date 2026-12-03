import pandas as pd

def export_testcases(result):
	
	rows = []
	req_id = result["requirement_id"]
	req_desc = result["requirement_summary"]
	
	for tc in result["test_cases"]:
		
		rows.append({
			"Requirement ID" : req_id,
			"Requirement Description" : req_desc,
			"Scenario ID" : tc["scenario_id"],
			"Test Case ID" : tc["tc_id"],
			"Title" : tc["title"],
			"Steps" : tc["steps"],
			"Expected Result" : tc["expected_result"],
			"Priority" : tc["priority"]

		})

	testcases_df = pd.DataFrame(rows)

	file_name = "test_cases.xlsx"
	#------------------
	#Traceability
	#---------------------
	trace_rows = []
	
	for tc in result.get("test_cases",[]):
		
		trace_rows.append({
			"Requirement ID": req_id,
			"Scenario ID" : tc.get("scenario_id",""),
			"Test Case ID" : tc.get("tc_id","")
		})
	traceability_df = pd.DataFrame(trace_rows)

#--------------------
#Write Muliple Sheets
#-------------------	
	with pd.ExcelWriter(file_name, engine="openpyxl") as writer:
		testcases_df.to_excel(
			writer,
			sheet_name="Test Cases",
			index=False
		)

		traceability_df.to_excel(
			writer,
			sheet_name="Traceability Matrix",
			index=False
		)
		
		
	#testcases_df.to_excel(
	#	file_name,
	#	index=False
	#)
	
	return file_name