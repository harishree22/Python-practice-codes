'''take customer name
 unit consumed (0 to 100)=1.5 rate, (101-200)= 2.5, (201-300)=4.5, (301-400)=6.0,
   fixed charge=50, and total bill(we need to find)
'''
customer_name = input("Enter customer name: ")
contact_number = input("Enter contact number: ")
units_consumed = int(input("Enter units consumed: "))
if units_consumed <= 100:
    rate = 1.5
elif 101 <= units_consumed <= 200:
    rate = 2.5
elif 201 <= units_consumed <= 300:
    rate = 4.5
elif 301 <= units_consumed <= 400:
    rate = 6.0
elif units_consumed > 400:
    rate = 6.5
fixed_charge = 50
total_bill = (units_consumed * rate) + fixed_charge
print("---------------------------------------")
print("        ELECTRICITY BILL DETAILS       ")
print("---------------------------------------")
print("Customer Name: ", customer_name)
print("Contact number: ", contact_number)
print("Units Consumed: ", units_consumed)
print("Rate per Unit: Rs.", rate)
print("Fixed Charge: Rs.", fixed_charge)
print("Total Bill: Rs.", total_bill)
print("---------------------------------------")
print("---------------------------------------")




