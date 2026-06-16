import pandas as pd
import matplotlib.pyplot as plt

# Load Dataset
df = pd.read_csv("StudentsPerformance.csv")

print("Dataset Shape:", df.shape)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Records")
print(df.duplicated().sum())

print("\nSummary Statistics")
print(df.describe())

# Average Scores
math_avg = df["math score"].mean()
reading_avg = df["reading score"].mean()
writing_avg = df["writing score"].mean()

print("\nAverage Scores")
print("Math:", round(math_avg,2))
print("Reading:", round(reading_avg,2))
print("Writing:", round(writing_avg,2))

# Chart 1
subjects = ["Math","Reading","Writing"]
scores = [math_avg,reading_avg,writing_avg]

plt.bar(subjects,scores)
plt.title("Average Scores by Subject")
plt.savefig("average_scores.png")
plt.show()

# Chart 2
plt.hist(df["math score"])
plt.title("Math Score Distribution")
plt.xlabel("Math Score")
plt.ylabel("Number of Students")
plt.savefig("math_distribution.png")
plt.show()

# Chart 3
gender_avg = df.groupby("gender")["math score"].mean()

gender_avg.plot(kind="bar")
plt.title("Average Math Score by Gender")
plt.savefig("gender_math_score.png")
plt.show()