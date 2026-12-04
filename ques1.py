import numpy as np


def main():
  n = int(input())
  arr = np.array([int(x) for x in input().split()[:n]])

  print(f"Max: {np.max(arr)}")
  print(f"Min: {np.min(arr)}")
  print(f"Mean: {np.mean(arr):.2f}")
  print(f"Odd indices: {arr[1::2].tolist()}")
  print(f"Plus 5: {(arr + 5).tolist()}")


if __name__ == "__main__":
  main()