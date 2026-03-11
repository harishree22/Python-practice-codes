name = input("Enter Customer Name: ")
contact_number = input("Enter Contact Number: ")
while True:
    if len(contact_number) != 10 or not contact_number.isdigit():
        print("Invalid contact number. Please enter a 10-digit number.")
        contact_number = input("Enter Contact Number: ")
    else:
        break
item = input("Enter Item Name: ")
quantity = int(input("Enter Quantity: "))
price_per_quantity = float(input("Enter Price per Quantity: "))
seller_state = input("Enter Seller State: ")
buyer_state = input("Enter Buyer State: ")
cgst_rate = 0.09
sgst_rate = 0.09
igst_rate = 0.18
if seller_state == buyer_state:
    tax_type = "CGST + SGST"
    tax_amount = quantity  * (cgst_rate + sgst_rate)* price_per_quantity
    total_price = (quantity * price_per_quantity) 
    applied_tax_rate = (cgst_rate + sgst_rate)
    total_amount = quantity * price_per_quantity + tax_amount
else:
    tax_type = "IGST"
    tax_amount = quantity * price_per_quantity * igst_rate
    total_price = (quantity * price_per_quantity) 
    applied_tax_rate = igst_rate
    total_amount = quantity * price_per_quantity + tax_amount

print("---------------------------------------------------")
print("                 INVOICE DETAILS                   ")
print("---------------------------------------------------")
print("Customer Name:                ", name)
print("Contact Number:               ", contact_number)
print("Item Name:                    ", item)
print("Quantity:                     ", quantity)
print("Price per Unit:               ", price_per_quantity)
print("---------------------------------------------------")
print("Subtotal:                    Rs.", total_price)
print("Tax Type:                       ", tax_type)
print("Tax Rate:                       ", applied_tax_rate * 100, "%")
print("Tax Amount:                  Rs.",tax_amount)
print("---------------------------------------------------")
print("Total Amount:                Rs.",total_amount)
print("---------------------------------------------------")
print("Thank you for shopping with us!")
print("---------------------------------------------------")




