# Final Lab Submissions (FPL19, FPL20, FPL22)

## FPL19: NumPy Array Analyzer (`ques1.py`)

### Sample 1 (Includes Negative Numbers and Zero)
**Input:**
5
-4 0 12 -8 10

**Output:**
Max: 12
Min: -8
Mean: 2.00
Odd indices: [0, -8]
Plus 5: [1, 5, 17, -3, 15]

### Sample 2 (Positive Numbers)
**Input:**
4
10 20 30 40

**Output:**
Max: 40
Min: 10
Mean: 25.00
Odd indices: [20, 40]
Plus 5: [15, 25, 35, 45]

### Sample 3 (Negative Numbers)
**Input:**
3
-15 -5 -10

**Output:**
Max: -5
Min: -15
Mean: -10.00
Odd indices: [-5]
Plus 5: [-10, 0, -5]

---

## FPL20: Pandas Filtering and Sorting (`ques2.py`)

### Sample 1 (Eligible Students + Tied Marks)
**Input:**
4
Riya 85 80
Aarav 92 90
Kabir 85 78
Neha 55 95

**Output:**
Aarav 92 90
Kabir 85 78
Riya 85 80
Total Eligible: 3

### Sample 2 (No Eligible Students)
**Input:**
3
Dev 58 82
Meera 75 70
Tara 40 60

**Output:**
No Eligible Students
Total Eligible: 0

### Sample 3 (Tied Marks & Boundary Values)
**Input:**
5
Zoya 70 75
Ananya 70 88
Vikram 60 75
Rohan 60 74
Ishaan 90 100

**Output:**
Ishaan 90 100
Ananya 70 88
Zoya 70 75
Vikram 60 75
Total Eligible: 4

---

## FPL22: Sales Visualization (`ques3.py`)

**Chart Source Note:** Both `sales_line.png` and `sales_bar.png` were generated using **Sample 1**.

### Sample 1 (Chart Source — Tie for Highest Sales)
**Input:**
4
Books 1250.5
Electronics 3400
Stationery 3400.00
Toys 950.25

**Output:**
Total Sales: 9000.75
Highest Sales Label: Electronics

### Sample 2 (Distinct Highest Sales)
**Input:**
3
Q1 1500
Q2 2250.5
Q3 1800.25

**Output:**
Total Sales: 5550.75
Highest Sales Label: Q2

### Sample 3 (Zero Sales Included)
**Input:**
3
Accessories 0
Apparel 420.5
Footwear 199.5

**Output:**
Total Sales: 620.00
Highest Sales Label: Apparel