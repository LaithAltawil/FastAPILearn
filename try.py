import requests

from Logging.MainLog import MLLogger

logger = MLLogger(name="API_Client", log_dir="logs")

# Get all tasks
response = requests.get("http://127.0.0.1:8000/tasks/")
tasks = response.json()

# Extract into separate arrays
task_ids = [task['id'] for task in tasks]
task_titles = [task['title'] for task in tasks]
task_descriptions = [task['description'] for task in tasks]
task_statuses = [task['completed'] for task in tasks]

logger.info(f"Task IDs: {task_ids}")
logger.info(f"Task Titles: {task_titles}")
logger.info(f"Task Descriptions: {task_descriptions}")
logger.info(f"Task Statuses: {task_statuses}")

print(f"IDs: {task_ids}")
print(f"Titles: {task_titles}")
print(f"Descriptions: {task_descriptions}")
print(f"Completed: {task_statuses}")
