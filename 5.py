# 5. Grocery Bill Generator: A customer purchases several grocery items from a shop. Create 
# a program that calculates the total bill, GST (18%), and the final payable amount.
n = int(input("Enter number of items: "))

total = 0

for i in range(n):
    name = input("Enter item name: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    amount = price * quantity
    total += amount

gst = total * 0.18
final_amount = total + gst

print("\n========== GROCERY BILL ==========")
print("Total Amount :", total)
print("GST (18%)    :", gst)
print("Final Amount :", final_amount)
print("==================================")