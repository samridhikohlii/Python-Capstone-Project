import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
  n = int(input())
  rows = []

  for _ in range(n):
    label, sales = input().split()
    rows.append({"Label": label, "Sales": float(sales)})

  df = pd.DataFrame(rows)
  order = df["Label"].tolist()

  # 1. Matplotlib line chart
  plt.figure(figsize=(8, 5))
  plt.plot(df["Label"], df["Sales"], marker="o")
  plt.title("Sales Trend")
  plt.xlabel("Label")
  plt.ylabel("Sales")
  plt.tight_layout()
  plt.savefig("sales_line.png")
  plt.close()

  # 2. Seaborn bar chart
  plt.figure(figsize=(8, 5))
  sns.barplot(data=df, x="Label", y="Sales", order=order)
  plt.title("Sales by Label")
  plt.xlabel("Label")
  plt.ylabel("Sales")
  plt.tight_layout()
  plt.savefig("sales_bar.png")
  plt.close()

  total_sales = df["Sales"].sum()
  top_label = df.loc[df["Sales"].idxmax(), "Label"]

  print(f"Total Sales: {total_sales:.2f}")
  print(f"Highest Sales Label: {top_label}")


if __name__ == "__main__":
  main()