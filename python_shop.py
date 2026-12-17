tot=int(input("Enter the amount:"))
if tot>=3000:
    memcard=input("Do you have membership card?")
    if memcard=="yes":
        discount=tot*20/100
    else:
        discount=tot*10/100
else:
    discount=0
amount_to_pay=tot-discount
print("Discount:",discount)
print("AmountToPay:",amount_to_pay)