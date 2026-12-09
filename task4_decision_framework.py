# TASK 4: DECISION FRAMEWORK

problems = [
    {
        "Problem": "GST Calculation on Invoices",
        "Input Type": "Invoice data, GST rates",
        "Output Type": "GST amount and total",
        "Latency": "Low",
        "Cost": "Low",
        "Explainability": "High",
        "Tool Choice": "Python Rules and Functions",
        "Human Review": "Yes, for exceptions",
        "AI Usage": "Not required for exact calculation"
    },
    {
        "Problem": "Current Employee Leave Balance",
        "Input Type": "Employee ID and leave records",
        "Output Type": "Available leave balance",
        "Latency": "Low",
        "Cost": "Low",
        "Explainability": "High",
        "Tool Choice": "SQL Database and Python",
        "Human Review": "For disputed records",
        "AI Usage": "Not required for exact DB lookup"
    },
    {
        "Problem": "Resume Ranking",
        "Input Type": "Resumes and job description",
        "Output Type": "Ranked candidate list",
        "Latency": "Medium",
        "Cost": "Medium",
        "Explainability": "High",
        "Tool Choice": "NLP and Machine Learning",
        "Human Review": "Mandatory",
        "AI Usage": "Should not make final hiring decisions"
    },
    {
        "Problem": "60-Page Contract Q&A",
        "Input Type": "Contract PDF and questions",
        "Output Type": "Answers with page references",
        "Latency": "Medium",
        "Cost": "Medium",
        "Explainability": "High",
        "Tool Choice": "RAG and LLM",
        "Human Review": "Legal review mandatory",
        "AI Usage": "Should not replace legal advice"
    },
    {
        "Problem": "Next Month Sales Forecast",
        "Input Type": "Historical sales data",
        "Output Type": "Predicted sales",
        "Latency": "Medium",
        "Cost": "Medium",
        "Explainability": "Medium",
        "Tool Choice": "Time Series Forecasting",
        "Human Review": "Review forecast assumptions",
        "AI Usage": "Not for guaranteed predictions"
    }
]


print("DECISION FRAMEWORK")
print("=" * 100)

for item in problems:

    print("\nProblem:", item["Problem"])

    for key, value in item.items():

        if key != "Problem":
            print(key + ":", value)

print("\nTASK 4 DECISION FRAMEWORK COMPLETED!")