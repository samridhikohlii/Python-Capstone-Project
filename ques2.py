import pandas as pd


def main():
  n = int(input())
  rows = []

  for _ in range(n):
    name, marks, attendance = input().split()
    rows.append({
        "name": name,
        "marks": float(marks),
        "attendance": float(attendance),
    })

  df = pd.DataFrame(rows)
  eligible = df[(df["marks"] >= 60) & (df["attendance"] >= 75)]

  if eligible.empty:
    print("No Eligible Students")
    print("Total Eligible: 0")
    return

  eligible = eligible.sort_values(
      by=["marks", "name"], ascending=[False, True]
  )

  for _, r in eligible.iterrows():
    m = int(r["marks"]) if float(r["marks"]).is_integer() else r["marks"]
    a = (
        int(r["attendance"])
        if float(r["attendance"]).is_integer()
        else r["attendance"]
    )
    print(f"{r['name']} {m} {a}")

  print(f"Total Eligible: {len(eligible)}")


if __name__ == "__main__":
  main()