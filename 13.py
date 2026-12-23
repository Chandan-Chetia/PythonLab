# 13. Write a python program that generates a grocery bill where a customer purchases several
#  grocery items from a shop. The bill must show the name of the item, price of the item, 
#  customers phone number, total amount, quantity, GST and final payable amount. Show terms 
#  and conditions note below the bill.(using dictionary)
phone = input("Enter customer phone number: ")
n = int(input("Enter number of items: "))

total = 0

print("\nEnter item details")

for i in range(n):
    name = input("Item name: ")
    price = float(input("Price: "))
    quantity = int(input("Quantity: "))

    amount = price * quantity
    total += amount

gst = total * 0.18
final_amount = total + gst

print("\n==========================================")
print("              GROCERY BILL")
print("==========================================")
print("Customer Phone:", phone)
print("------------------------------------------")
print("Total Amount   :", total)
print("GST (18%)      :", gst)
print("Final Payable  :", final_amount)
print("==========================================")
print("Terms & Conditions:")
print("1. Goods once sold cannot be returned.")
print("2. GST is charged at 18%.")
print("3. Please check your bill before leaving.")
print("==========================================")