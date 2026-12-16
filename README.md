# 🐍 Week 1 – Weekly Assessment
## Python & Data Engineering 🚀

📅 **Duration:** 1 Day (Approximately 6 Hours)  
👨‍💻 **Mode:** Individual Hands-on Assessment  
🎯 **Topics:** Python, OOP, File Handling, APIs, NumPy, Pandas, Matplotlib, Git & GitHub, Jupyter Notebook.

---

## 📌 Project Overview

This project is part of the Week 1 Python & Data Engineering assessment.

The objective is to analyse employee and department data provided by the HR team using Python programming, data cleaning, API integration, data analysis and visualization.

The project demonstrates Python fundamentals, object-oriented programming, file handling, REST APIs, NumPy, Pandas, Matplotlib, Git and GitHub workflows.

---

## 🎯 Tasks Completed

### 🟢 Task 1 – Python Core, OOP and Errors

**Concepts Covered:**
- Functions with default arguments, `*args` and `**kwargs`.
- Lambda functions and list comprehensions.
- Map and Filter operations.
- Classes and Objects.
- Inheritance and `super()`.
- Custom Exceptions and Error Handling.
- For loops using `break` and `continue`.

**Key Activities:**
- Created a bonus calculation function with a salary cap.
- Created Employee and Manager classes.
- Implemented InvalidSalaryError for negative salaries.
- Filtered employees based on salary and city.
- Applied a 10% salary increase using map and lambda.

### 🔵 Task 2 – Files, APIs and Environment

**Concepts Covered:**
- Virtual Environment (`venv`).
- Requirements.txt.
- CSV and JSON file handling.
- REST API integration using Requests.
- Environment variables using python-dotenv.
- Exception handling and HTTP status codes.
- Gitignore configuration.

**Key Activities:**
- Read employee records using `csv.DictReader`.
- Generated `employees.json` and `high_earners.csv`.
- Stored API_KEY in `.env`.
- Retrieved user information from JSONPlaceholder API.
- Handled Timeout, ConnectionError and 404 errors.
- Parsed nested JSON using `.get()`.

### 🟣 Task 3 – NumPy, Pandas and Matplotlib

**Concepts Covered:**
- NumPy arrays and broadcasting.
- Array shape and axis operations.
- Weighted scores using `np.dot()`.
- Pandas DataFrames and data cleaning.
- Missing value handling and duplicate removal.
- GroupBy and aggregation.
- Inner, Left and Outer joins using `pd.merge()`.
- Data visualization using Matplotlib.

**Key Activities:**
- Created a 4 × 3 student marks array.
- Calculated student and subject averages.
- Added grace marks using broadcasting.
- Loaded and cleaned employee datasets.
- Filled missing salaries using median.
- Calculated department headcount and salary statistics.
- Merged employee and department datasets.
- Created four charts:
  - 📊 Bar Chart
  - 📈 Histogram
  - 🔵 Scatter Plot
  - 📉 Line Chart

### 🟠 Task 4 – Git, Terminal and Jupyter Notebook

**Concepts Covered:**
- Git initialization and repository management.
- Branching and commits.
- Feature branch workflow.
- Pull Requests and merging.
- Merge conflict resolution.
- Terminal commands (`mkdir`, `mv`, `cp`, `grep`).
- Jupyter Notebook and Markdown.
- `%timeit` performance testing.
- Jupyter nbconvert.

**Key Activities:**
- Created the `week1-assessment` GitHub repository.
- Worked on `feature/analysis` branch.
- Created the project folder structure.
- Used grep to find Chennai in the employee dataset.
- Created a Jupyter Notebook with Markdown headings.
- Compared execution performance using `%timeit`.
- Exported the notebook into a Python script.
- Created and merged a Pull Request.
- Resolved a deliberate README merge conflict.

---

## 📂 Project Structure

```text
week1-assessment/
│
├── Task_1/
│   ├── employees.csv
│   └── main.py
│
├── Task_2/
│   ├── employees.csv
│   ├── employees.json
│   ├── high_earners.csv
│   ├── users.json
│   ├── requirements.txt
│   └── .gitignore
│
├── Task_3/
│   ├── data/
│   ├── notebooks/
│   ├── reports/
│   ├── src/
│   └── charts/
│
├── Task_4/
│   ├── data/
│   ├── notebooks/
│   ├── reports/
│   ├── src/
│   └── git-log-graph.png
│
└── README.md
```

---

## ⚙️ Installation and Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/yoh o hari/week1-assessment.git
```

Replace the repository URL with your actual GitHub HTTPS URL.

### 2️⃣ Navigate to the Project

```bash
cd week1-assessment
```

### 3️⃣ Create a Virtual Environment

```bash
python -m venv .venv
```

### 4️⃣ Activate Virtual Environment

**Windows:**

```powershell
.venv\Scripts\activate
```

### 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

Required libraries:

- pandas
- numpy
- matplotlib
- requests
- python-dotenv

### 6️⃣ Run Python Files

```bash
python main.py
```

Run the respective Python files from their task folders.

### 7️⃣ Run Jupyter Notebook

```bash
jupyter notebook
```

Open the notebook inside the `notebooks/` folder.

---

## 🔐 Environment Variables

Create a `.env` file to store API credentials.

```env
API_KEY=your_api_key_here
```

⚠️ Never commit `.env` files, API keys or passwords to GitHub.

Add this to `.gitignore`:

```text
.env
.venv/
__pycache__/
*.pyc
```

---

## 📊 Five-Line Summary of Findings

1. 👥 Analysed employee information across Sales, HR, IT and Finance departments.
2. 💰 Identified employees earning above ₹50,000 using Python filtering operations.
3. 🧹 Cleaned employee data by handling missing salaries, duplicates and incorrect data types.
4. 📈 Used NumPy, Pandas and Matplotlib to calculate statistics and visualize employee data.
5. 🚀 Successfully practised Git branching, commits, Pull Requests and merge conflict resolution.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| 🐍 Python | Programming |
| 📊 NumPy | Numerical calculations |
| 🐼 Pandas | Data analysis and cleaning |
| 📈 Matplotlib | Data visualization |
| 🌐 Requests | REST API integration |
| 📓 Jupyter | Interactive notebooks |
| 🔧 Git | Version control |
| 🐙 GitHub | Repository hosting |
| 💻 VS Code | Code editor |

---

## 📸 Submission

The following deliverables are included in the assessment:

- ✅ Python source files.
- ✅ CSV and JSON output files.
- ✅ Jupyter Notebook.
- ✅ Exported Python script.
- ✅ Data visualization charts.
- ✅ README documentation.
- ✅ Git log graph screenshot.
- ✅ GitHub Pull Request link.

---

## 👨‍💻 Author

**Week 1 – Python & Data Engineering Trainee**

📚 Learning Python, Data Analysis and Data Engineering.

⭐ *Learning by Doing – Building Strong Python Fundamentals!*
