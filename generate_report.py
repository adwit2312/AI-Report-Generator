from jinja2 import Environment, FileSystemLoader
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

project_data = {
    "project_name": "Enterprise Research Bot",
    "overview": "This project is an AI-powered research assistant that helps users generate structured research responses using Azure OpenAI and Python.",
    "total_queries": 765,
    "feature_count": 4,
    "accuracy": 92,
    "features": [
        "Accepts user research questions",
        "Generates structured AI responses",
        "Uses Azure OpenAI for language generation",
        "Includes production-ready setup with environment variables"
    ],
    "conclusion": "This project demonstrates practical AI agent development skills, including API integration, prompt design, reporting, and portfolio presentation."
}

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
queries = [75, 100, 125, 175, 215, 275]

plt.figure(figsize=(8, 5))
plt.bar(days, queries)
plt.title("Daily Queries Answered", fontsize=16)
plt.xlabel("Day", fontsize=14)
plt.ylabel("Queries", fontsize=14)
plt.xticks(fontsize=12)
plt.yticks(fontsize=12)
plt.tight_layout()
plt.savefig("outputs/daily_queries.png")
plt.close()

env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("report_template.html")

rendered_report = template.render(project_data)

with open("outputs/project_report.html", "w", encoding="utf-8") as file:
    file.write(rendered_report)

print("Report generated successfully: outputs/project_report.html")