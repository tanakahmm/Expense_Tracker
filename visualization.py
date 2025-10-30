import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("Income_and_expenditures.csv")
columns = list(df.columns)
print("Available columns:")
for i, col in enumerate(columns):
    print(f"{i}: {col}")

x_idx = int(input("\nSelect the X-axis column (enter number): "))
y_idx = int(input("Select the Y-axis column (enter number): "))

x_col = columns[x_idx]
y_col = columns[y_idx]

print("\nGraph types: 1=Scatter, 2=Line, 3=Bar, 4=Histogram")
graph_type = int(input("Select the graph type (enter number): "))


if graph_type == 1:
    plt.scatter(df[x_col], df[y_col])
    plt.title(f"Scatter Plot: {x_col} vs {y_col}")
elif graph_type == 2:
    plt.plot(df[x_col], df[y_col])
    plt.title(f"Line Plot: {x_col} vs {y_col}")
elif graph_type == 3:
    # Bar plot: counts by category (works well for categorical)
    df.groupby(x_col)[y_col].mean().plot(kind='bar')
    plt.title(f"Bar Plot: {y_col} by {x_col}")
elif graph_type == 4:
    plt.hist(df[x_col])
    plt.title(f"Histogram: {x_col}")
else:
    print("Invalid graph type!")

plt.xlabel(x_col)
plt.ylabel(y_col if graph_type != 4 else '')
plt.show()