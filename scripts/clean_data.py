import pandas as pd
df = pd.read_csv("data/ds_salaries.csv")
df = df[
    [
        "work_year",
        "experience_level",
        "employment_type",
        "job_title",
        "salary_in_usd",
        "employee_residence",
        "remote_ratio",
        "company_location",
        "company_size"
    ]
]
df = df.dropna(subset=["salary_in_usd"])
df.to_csv("data/clean_jobs.csv", index=False)
print("Data cleaned successfully!")
