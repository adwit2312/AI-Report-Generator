# Sample Code

This document highlights key sections of the project code and explains their purpose.

---

## 1. Project Data Definition

```python
project_data = {
    "project_name": "AI Report Generator",
    "overview": "Python-based reporting system",
    "total_queries": 765,
    "feature_count": 4,
    "accuracy": 92
}
```

### Purpose

This dictionary stores the project information that will be inserted into the final report. It allows the report content to be updated without modifying the HTML template.

---

## 2. Generating a Data Visualization

```python
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
queries = [75, 100, 125, 175, 215, 275]

plt.figure(figsize=(8, 5))
plt.bar(days, queries)
plt.title("Daily Queries Answered")
plt.xlabel("Day")
plt.ylabel("Queries")
plt.savefig("outputs/daily_queries.png")
plt.close()
```

### Purpose

This code creates a bar chart using Matplotlib and saves it as an image. The chart is later included in the generated report to visually represent project metrics.

---

## 3. Loading the HTML Template

```python
env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("report_template.html")
```

### Purpose

Jinja2 is used to load a reusable HTML template. This separates the presentation layer from the application logic and makes report customization easier.

---

## 4. Rendering the Report

```python
rendered_report = template.render(project_data)
```

### Purpose

This line inserts the project data into the HTML template and generates the final report content.

---

## 5. Saving the Report

```python
with open("outputs/project_report.html", "w", encoding="utf-8") as file:
    file.write(rendered_report)
```

### Purpose

The generated HTML report is saved to the outputs folder so it can be opened in a web browser.

---

## Skills Demonstrated

The code in this project demonstrates:

- Python Programming
- Data Visualization with Matplotlib
- HTML Report Generation
- Template-Based Development using Jinja2
- File Handling
- Software Documentation
- GitHub Portfolio Development