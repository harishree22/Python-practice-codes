name = input("Enter Customer Name: ").strip()
while True:
    contact_number = input("Enter 10-digit Contact Number: ").strip()
    if len(contact_number) == 10 and contact_number.isdigit():
        break
    print("Invalid input. Please ensure it is exactly 10 digits.")

item = input("Enter Item Name: ").strip()

quantity = int(input("Enter Quantity: "))
price_per_unit = float(input("Enter Price per Quantity: "))
seller_state = input("Enter Seller State: ").strip().lower()
buyer_state = input("Enter Buyer State: ").strip().lower()


cgst_rate = 0.09  
sgst_rate = 0.09  
igst_rate = 0.18  

subtotal = quantity * price_per_unit

if seller_state == buyer_state:
    tax_type = "CGST + SGST"
    applied_tax_rate = (cgst_rate + sgst_rate)
    tax_amount = subtotal * applied_tax_rate
else:
    tax_type = "IGST"
    applied_tax_rate = igst_rate
    tax_amount = subtotal * applied_tax_rate

total_amount = subtotal + tax_amount


print("\n" + "-"*40) 
print(f"{'INVOICE DETAILS':^40}")
print("-"*40)
print(f"Customer Name:  {name}")
print(f"Contact No:     {contact_number}")
print(f"Item:           {item}")
print(f"Quantity:       {quantity}")
print(f"Price/Unit:     Rs. {price_per_unit:.2f}")
print("-"*40)
print(f"Subtotal:       Rs. {subtotal:.2f}")
print(f"Tax Type:       {tax_type}")
print(f"Tax Rate:       {applied_tax_rate * 100}%")
print(f"Tax Amount:     Rs. {tax_amount:.2f}")
print("-"*40)
print(f"Total Amount:   Rs. {total_amount:.2f}")
print("-"*40)
print(f"{'Thank you for shopping!':^40}")
print("-"*40)