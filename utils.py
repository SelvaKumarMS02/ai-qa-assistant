from datetime import datetime

def generate_requirement_id():
	return f"REQ-{datetime.now().strftime('%Y%m%d%H%M%S')}"