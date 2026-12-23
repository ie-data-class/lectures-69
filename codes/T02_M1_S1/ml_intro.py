# %% [markdown]
# # Session 1: What Is Machine Learning? + pandas Essentials
#
# Companion to `lectures/T02_M1_S1/_ml_intro.tex`.
# Paste each `# %%` cell into its own Colab / Kaggle cell and run it.
#
# - Cells 2-8:  the 8-row coffee-shop table: check every number in the note.
# - Cell 9:     one first-half Pivot Table question on the FoodSales data.
# - Cells 10-12: first look at the Lanna Caps shift log used in Sessions 2-7.
#
# Before running a cell, write down what you expect it to print.

# %% Cell 1: setup
import matplotlib.pyplot as plt
import pandas as pd
from IPython.display import display

DATA_URL = "https://raw.githubusercontent.com/ie-data-class/lectures-69/main/dataset"

# %% Cell 2: type in the 8-row coffee-shop table from the note
df = pd.DataFrame(
    {
        "OrderID": [101, 102, 103, 104, 105, 106, 107, 108],
        "Day": ["Mon", "Mon", "Tue", "Tue", "Wed", "Thu", "Fri", "Fri"],
        "Shift": ["Morning", "Morning", "Afternoon", "Evening",
                  "Morning", "Afternoon", "Morning", "Afternoon"],
        "Customer": ["Student", "Regular", "Student", "Regular",
                     "Student", "Student", "Regular", "Student"],
        "Drink": ["Latte", "Americano", "Cappuccino", "Espresso",
                  "Es Yen", "Milk Tea", "Americano", "Latte"],
        "Sales": [5.50, 3.00, 4.75, 2.50, 5.50, 4.75, 3.75, 4.00],
        "Wait": [4.5, 2.0, 3.5, 1.0, 5.0, 3.0, 4.0, 4.5],
    }
)
# The same table from a file (this is how real data arrives):
# df = pd.read_csv(f"{DATA_URL}/coffee_shop.csv")

# %% Cell 3: pandas basics - look before you compute (note Section 3.1)
display(df.head())
print("shape:", df.shape)   # (rows, columns)
print(df.dtypes)            # Sales, Wait = numbers; Day, Shift, ... = text
# Grain: one row = one order
print("unique OrderIDs:", df["OrderID"].nunique())

# %% Cell 4: select columns (note Section 3.2)
display(df["Sales"])                  # one column -> Series
print("total sales :", df["Sales"].sum())
print("median wait :", df["Wait"].median())
print("two columns :", df[["Day", "Sales"]].shape)   # list of names -> DataFrame
print(df["Sales"].to_numpy())         # a Series is a numpy array with labels

# %% Cell 5: filter rows with a condition (note Section 3.3)
mask = df["Shift"] == "Morning"
print(mask.tolist())
display(df[mask])
print("Morning mean wait:", df[mask]["Wait"].mean())

# Two conditions: use & (not `and`) and wrap each condition in brackets
display(df[(df["Shift"] == "Morning") & (df["Customer"] == "Student")])

# %% Cell 6: new column from arithmetic (note Section 3.4)
df["Sales_THB"] = df["Sales"] * 35   # whole column at once, no loop
display(df[["OrderID", "Sales", "Sales_THB"]])
df = df.drop(columns="Sales_THB")    # remove it again; not used below

# %% Cell 7: split -> apply -> combine (note Section 4)
# Rows = Day, Values = Sales, Summarize by = Sum
sales_by_day = df.groupby("Day")["Sales"].sum()
display(sales_by_day)  # alphabetical order: Fri, Mon, Thu, Tue, Wed

# Put the days back in calendar order, like the note
sales_by_day = sales_by_day.reindex(["Mon", "Tue", "Wed", "Thu", "Fri"])
display(sales_by_day)
print("Highest:", sales_by_day.idxmax(), "| check total:", sales_by_day.sum())

# The result is a Series, so it plots directly with matplotlib
ax = sales_by_day.plot.bar(color="steelblue", rot=0)
ax.set_ylabel("Total sales")
ax.set_title("Total sales by day")
plt.show()

# %% Cell 8: mean with count (note Section 4.1)
wait_by_shift = df.groupby("Shift")["Wait"].agg(["sum", "count", "mean"])
display(wait_by_shift.round(3))
# The Evening mean comes from count = 1. Never report a mean without its count.

# %% Cell 9: FoodSales (first half): which province has the highest quantity?
food = pd.read_csv(f"{DATA_URL}/food_sales.csv")
print(food.shape)   # one row = one shipment
by_province = food.groupby("Province")["Quantity"].agg(["sum", "count"])
display(by_province.sort_values("sum", ascending=False))
# Same answer as your Excel Pivot Table?

# %% Cell 10: the Lanna Caps shift log
log = pd.read_csv(f"{DATA_URL}/shift_log.csv")
print(log.shape)    # one row = one machine in one shift
display(log.head())
print(log.dtypes)

# %% Cell 11: the mean of a 0/1 column is a rate (note Section 4.2)
print("failure rate:", log["failure_next_shift"].mean().round(4))
display(log.groupby("shift")["failure_next_shift"].agg(["mean", "count"]).round(4))
# Which shift fails most often? What differs between the shifts?

# %% Cell 12: features and target (note Section 5)
X = log[["barrel_temp", "vibration"]]   # features: a DataFrame
y = log["failure_next_shift"]           # target:   a Series
print("X:", X.shape, "| y:", y.shape)

# Look closely before trusting the data. Do you see anything strange?
display(X.describe().round(2))
# We deal with it in Session 2.

# Exit question: which three columns would you use as features, and why?
print(log.columns.tolist())
