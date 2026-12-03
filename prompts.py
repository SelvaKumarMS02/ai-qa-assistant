TESTCASE_PROMPT= """
You are a senior QA Lead

Analyse the requirements below.

Generate:

1.only two negative scenarios


output in valid JSON.

Do not include:

	-markdown
	-explanation
	-comments
	-code blocks

	Start response with {{
	End response with }}

JSON Format:

{{
  "requirement_id":"{requirement_id}",
  "requirement_summary":"to validate the login functionality of the website",
  "scenarios": [
    {{
    "scenario_id":"TS_01",
    "title":"" 
    }}
   ],

  "test_cases":[
  {{
    "tc_id":"TS_01_TC_01",
    "scenario_id":"TS_01",
    "title":"",
    "steps":"",
    "expected_result":"",
    "priority":""

  }}

  ]


}}

Requirement ID:
{requirement_id}

Requirement:
{requirement}
"""
