from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


DATA_DIR = Path(__file__).resolve().parent


def run_numpy_analysis() -> None:
    marks = np.array(
        [
            [78, 85, 92],
            [88, 76, 80],
            [90, 93, 87],
            [67, 74, 81],
        ]
    )
    weights = np.array([0.2, 0.3, 0.5])
    grace_marks = marks + 5

    print("NumPy marks analysis")
    print("Marks shape:", marks.shape)
    print("Student averages:", marks.mean(axis=1))
    print("Subject averages:", marks.mean(axis=0))
    print("Marks after 5 grace marks:\n", grace_marks)
    print("Weighted scores:", np.dot(grace_marks, weights))


def load_and_clean_employees() -> pd.DataFrame:
    employees = pd.read_csv(DATA_DIR / "employees.csv")

    print("\nEmployees DataFrame info:")
    employees.info()
    print("\nEmployees description:")
    print(employees.describe(include="all"))
    print("\nUsing loc (first three employee names):")
    print(employees.loc[0:2, ["name", "department", "salary"]])
    print("\nUsing iloc (first three rows and columns):")
    print(employees.iloc[0:3, 0:3])
    print("\nFiltering employees with salary values:")
    print(employees.loc[employees["salary"].notna(), ["name", "salary"]])

    employees["id"] = pd.to_numeric(employees["id"], errors="raise").astype("int64")
    employees["salary"] = pd.to_numeric(employees["salary"], errors="raise")
    duplicate_count = int(employees.duplicated().sum())
    missing_salary_count = int(employees["salary"].isna().sum())
    if duplicate_count != 1 or missing_salary_count != 2:
        raise ValueError(
            "Expected exactly one duplicate row and two missing salaries in employees.csv; "
            f"found {duplicate_count} duplicates and {missing_salary_count} missing salaries."
        )

    employees = employees.drop_duplicates().copy()
    median_salary = employees["salary"].median()
    employees["salary"] = employees["salary"].fillna(median_salary).astype("float64")
    employees["department"] = employees["department"].astype("string")
    employees["name"] = employees["name"].astype("string")
    employees["city"] = employees["city"].astype("string")

    print(f"\nDropped {duplicate_count} duplicate row(s).")
    print(f"Filled {missing_salary_count} missing salaries with median {median_salary:.2f}.")
    print("\nCleaned data types:")
    print(employees.dtypes)
    return employees


def create_charts(
    employees: pd.DataFrame, department_summary: pd.DataFrame
) -> None:
    charts_dir = DATA_DIR / "charts"
    charts_dir.mkdir(exist_ok=True)

    department_salary = department_summary["average_salary"]
    department_salary.plot(kind="bar", color="steelblue", label="Average salary")
    plt.title("Average Salary by Department")
    plt.xlabel("Department")
    plt.ylabel("Average salary")
    plt.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "department_salary_bar.png")
    plt.close()
    print(
        "Bar insight: Finance has the highest average salary among departments with employees."
    )

    plt.hist(employees["salary"], bins=6, color="darkorange", edgecolor="black", label="Employees")
    plt.title("Employee Salary Distribution")
    plt.xlabel("Salary")
    plt.ylabel("Number of employees")
    plt.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "salary_histogram.png")
    plt.close()
    print(
        "Histogram insight: Most employee salaries fall in the middle salary ranges, "
        "with fewer salaries at the extremes."
    )

    plt.scatter(
        employees["id"],
        employees["salary"],
        color="seagreen",
        label="Employee salary",
    )
    plt.title("Salary by Employee ID")
    plt.xlabel("Employee ID")
    plt.ylabel("Salary")
    plt.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "salary_scatter.png")
    plt.close()
    print(
        "Scatter insight: Salary varies across employee IDs, so ID does not show a clear "
        "salary trend."
    )

    ordered_employees = employees.sort_values("id")
    plt.plot(
        ordered_employees["id"],
        ordered_employees["salary"],
        marker="o",
        color="mediumpurple",
        label="Employee salary",
    )
    plt.title("Salary Trend Across Employee IDs")
    plt.xlabel("Employee ID")
    plt.ylabel("Salary")
    plt.legend()
    plt.tight_layout()
    plt.savefig(charts_dir / "salary_line.png")
    plt.close()
    print(
        "Line insight: The salary line fluctuates across employees rather than increasing "
        "consistently."
    )


def run_pandas_analysis() -> None:
    employees = load_and_clean_employees()
    departments = pd.read_csv(DATA_DIR / "departments.csv")
    departments["department"] = departments["department"].astype("string")
    departments["head"] = departments["head"].astype("string")
    departments["budget"] = pd.to_numeric(departments["budget"], errors="raise").astype(
        "int64"
    )

    department_summary = (
        employees.groupby("department")
        .agg(
            headcount=("id", "count"),
            average_salary=("salary", "mean"),
            maximum_salary=("salary", "max"),
        )
        .round({"average_salary": 2})
    )
    print("\nHeadcount, average salary, and maximum salary by department:")
    print(department_summary)
    expected_order = ["Sales", "HR", "IT", "Finance"]
    headcounts = department_summary["headcount"]
    headcount_text = " | ".join(
        f"{department} {int(headcounts[department])}"
        for department in expected_order
        if department in headcounts.index
    )
    print("Headcount:", headcount_text)

    summary_for_merge = department_summary.reset_index()
    print("\nInner merge:")
    print(pd.merge(departments, summary_for_merge, on="department", how="inner"))
    print("\nLeft merge:")
    print(pd.merge(departments, summary_for_merge, on="department", how="left"))
    outer_merge = pd.merge(
        departments,
        summary_for_merge,
        on="department",
        how="outer",
        indicator=True,
    )
    print("\nOuter merge:")
    print(outer_merge)
    no_employee_departments = outer_merge.loc[
        outer_merge["_merge"] == "left_only", "department"
    ].tolist()
    print(
        "Outer join: department with no employees listed:",
        ", ".join(no_employee_departments) if no_employee_departments else "None",
    )

    create_charts(employees, department_summary)


if __name__ == "__main__":
    run_numpy_analysis()
    run_pandas_analysis()
