import ollama
print("ollama imported successfully")
import json

from prompts import TESTCASE_PROMPT

def generate_testcases(requirement,requirement_id):

	prompt = TESTCASE_PROMPT.format(
			requirement=requirement,
			requirement_id=requirement_id
		)

	response = ollama.chat(
		model = 'qwen2.5:7b',
		messages = [
			{
				"role":"user",
				"content":prompt
			}
		]
	)

	print("Response Generated Successfully!!")

	ai_response =  response['message']['content']

	try: 
	   return json.loads(ai_response)

	except Exception:
	   return{
		"error":"Invalid JSON received",
		"raw_response": ai_response
		}