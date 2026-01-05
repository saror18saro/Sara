import pandas as pd
df = pd.read_csv("25pcs940.csv",encoding = "latin1")
#Show first 5 rows
print(df.head())
#Display total number of rows and column
print(df.shape)
#show only specific column
print(df[["Customer_Name", "Restaurant", "Total_Amount"]])
#find total sales amount
print(df["Total_Amount"].sum())
#Group total sales by restaurant
print(df.groupby("Restaurant")["Total_Amount"].sum())
#count how many order used each payment method
print(df["Payment_Method"].value_counts())
#find the average delivery time
print(df["Delivery_Time(mins)"].mean())
#Find the restaurant with the highest total revenue
print(df.groupby("Restaurant")["Total_Amount"].sum().idxmax())
#Sort all order by total amount 
print(df.sort_values("Total_Amount", ascending=False))
#Find total sales per order date
print(df.groupby("Order_Date")["Total_Amount"].sum())
