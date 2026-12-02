# %% [markdown]
# # Session 1: Industrial Data & Summarizing (Pivot Table -> groupby)
#
# Companion to `lectures/T02_M1_S1/_summarizing.tex`.
# Paste each `# %%` cell into its own Colab / Kaggle cell and run it.
#
# - Cells 2-6:   the 8-row coffee-shop table + pandas basics (note Section 5).
# - Cells 7-11:  reproduce every number in the note (check against your hand calculation).
# - Cells 12-14: re-answer the first-half Pivot Table questions on the FoodSales data.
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

# %% Cell 3: pandas basics - look before you compute (note Section 5.1)
display(df.head())
print("shape:", df.shape)   # (rows, columns)
print(df.dtypes)            # Sales, Wait = numbers; Day, Shift, ... = text
# Grain: one row = one order
print("unique OrderIDs:", df["OrderID"].nunique())

# %% Cell 4: select columns (note Section 5.2)
display(df["Sales"])                  # one column -> Series
print("total sales :", df["Sales"].sum())
print("median wait :", df["Wait"].median())
print("two columns :", df[["Day", "Sales"]].shape)   # list of names -> DataFrame
print(df["Sales"].to_numpy())         # a Series is a numpy array with labels

# %% Cell 5: filter rows with a condition (note Section 5.3)
mask = df["Shift"] == "Morning"
print(mask.tolist())
display(df[mask])
print("Morning mean wait:", df[mask]["Wait"].mean())

# Two conditions: use & (not `and`) and wrap each condition in brackets
display(df[(df["Shift"] == "Morning") & (df["Customer"] == "Student")])

# %% Cell 6: new column from arithmetic (note Section 5.4)
df["Sales_THB"] = df["Sales"] * 35   # whole column at once, no loop
display(df[["OrderID", "Sales", "Sales_THB"]])
df = df.drop(columns="Sales_THB")    # remove it again; not used below

# %% Cell 7: split -> apply -> combine (note Section 3)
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

# %% Cell 9: count by customer type (note Section 4.2)
display(df.groupby("Customer").size())

# %% Cell 10: two-way table (note Section 4.3)
# Rows = Shift, Columns = Customer, Values = count of OrderID
two_way = df.pivot_table(index="Shift", columns="Customer",
                         values="OrderID", aggfunc="count")
display(two_way)  # empty combinations show as NaN

two_way = df.pivot_table(index="Shift", columns="Customer",
                         values="OrderID", aggfunc="count",
                         fill_value=0, margins=True, margins_name="Total")
display(two_way)  # for a count, "no rows" really means 0

# %% Cell 11: when a summary misleads (note Section 7)
defects = pd.Series([3, 4, 2, 5, 40], name="defects_per_shift")
print("mean   =", defects.mean())    # 10.8
print("median =", defects.median())  # 4.0
print("count  =", defects.count())

# Exit question: count vs rate
machines = pd.DataFrame(
    {"machine": ["A", "B"], "defects_per_shift": [12, 8], "caps_per_shift": [1000, 400]}
)
machines["defect_rate_%"] = 100 * machines["defects_per_shift"] / machines["caps_per_shift"]
display(machines)

# %% Cell 12: load FoodSales (the Pivot Table data from the first half)
food = pd.read_csv(f"{DATA_URL}/food_sales.csv", parse_dates=["Order Date"])
display(food.head())
print(food.shape)
# Grain: one row = one shipment (one date, one province, one product/flavor)

# %% Cell 13: Q1 Which province has the highest shipping quantity and total cost?
by_province = (
    food.groupby("Province")[["Quantity", "Total Cost"]]
    .sum()
    .sort_values("Quantity", ascending=False)
)
display(by_province)

# %% Cell 14: Q2 Which product type is the best-selling?
by_product = food.groupby("Product Type")["Quantity"].sum().sort_values(ascending=False)
display(by_product)
by_product.plot.bar(rot=0, ylabel="Quantity", title="Quantity by product type")
plt.show()

# %% [markdown]
# ## Homework (not run in class)
#
# Q5 from the first-half slides: *In which month was the shipping volume highest?*
#
# - The data covers 2020-2021. Decide first what "month" means:
#   a year-month (e.g. 2020-06) or a calendar month with both years combined?
# - Hint: `food["Order Date"].dt.to_period("M")` gives the year-month,
#   `food["Order Date"].dt.month` gives the calendar month (1-12).
# - Use it as the `groupby` key, sum `Quantity`, and find the largest with `.idxmax()`.
# - Compare with your Excel Pivot Table answer. Do they agree? Why or why not?
