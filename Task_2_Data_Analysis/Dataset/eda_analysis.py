
import pandas as pd

# Load HR Attrition Dataset
df = pd.read_csv("WA_Fn-UseC_-HR-Employee-Attrition.csv")

# Display first 5 rows
print("HR ATTRITION DATASET")
print(df.head())

# Dataset shape
print("\nDATASET SHAPE")
print("Rows and Columns:", df.shape)

# Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nEDA INITIAL INSPECTION COMPLETED!")

# Missing Values Analysis

print("\nMISSING VALUES ANALYSIS")

missing_values = df.isnull().sum()

print(missing_values)

print("\nTotal Missing Values:", missing_values.sum())

# Duplicate Records Analysis

print("\nDUPLICATE RECORDS ANALYSIS")

duplicate_count = df.duplicated().sum()

print("Total Duplicate Rows:", duplicate_count)

if duplicate_count == 0:
    print("No Duplicate Records Found")
else:
    print("Duplicate Records Found")


# Attrition Analysis

print("\nATTRITION ANALYSIS")

attrition_counts = df["Attrition"].value_counts()

print(attrition_counts)

print("\nAttrition Percentage:")
print(df["Attrition"].value_counts(normalize=True) * 100)

# Department-wise Attrition Analysis

print("\nDEPARTMENT-WISE ATTRITION")

department_attrition = df[df["Attrition"] == "Yes"]["Department"].value_counts()

print(department_attrition)

# Gender-wise Attrition Analysis
print("\nGENDER-WISE ATTRITION")
gender_attrition = df[df["Attrition"] == "Yes"]["Gender"].value_counts()
print(gender_attrition)

# Overtime-wise Attrition Analysis
print("\nOVERTIME-WISE ATTRITION")
overtime_attrition = df[df["Attrition"] == "Yes"]["OverTime"].value_counts()
print(overtime_attrition)

# Job Role-wise Attrition Analysis
print("\nJOB ROLE-WISE ATTRITION")
jobrole_attrition = df[df["Attrition"] == "Yes"]["JobRole"].value_counts()
print(jobrole_attrition)

# Age Group-wise Attrition Analysis
print("\nAGE GROUP-WISE ATTRITION")

attrition_df = df[df["Attrition"] == "Yes"].copy()

attrition_df["AgeGroup"] = pd.cut(
    attrition_df["Age"],
    bins=[0, 25, 35, 45, 55, 100],
    labels=["18-25", "26-35", "36-45", "46-55", "56-65"],
    include_lowest=True
)

print(attrition_df["AgeGroup"].value_counts().sort_index())
# Save EDA Results
print("\nEDA ANALYSIS COMPLETED SUCCESSFULLY!")
print("Total Employees:", len(df))
print("Total Employees Left:", (df["Attrition"] == "Yes").sum())
print("Attrition Rate:", round((df["Attrition"] == "Yes").mean() * 100, 2), "%")

print("\nAGE GROUP CHECK")
print("Employees Left:", len(attrition_df))
print("Employees Included in Age Groups:", attrition_df["AgeGroup"].notna().sum())
print("Employees Not Included:", attrition_df["AgeGroup"].isna().sum())