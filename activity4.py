num=5
if num>0:
    print("positive number")

if num<0:
    print("nagitive number")

team=input("Enter winning team").lower()
if team=="norway":
    print("Won the match with Brazil")
else:
    print("Lost the match with Norway")

actual_amount=float(input("Enter buying price= "))
selling_amount=float(input("Enter selling price= "))
if selling_amount>actual_amount:
    profit=selling_amount-actual_amount
    print("profit= ",profit)
else:
    loss=actual_amount-selling_amount
    print("loss= ",loss)

i = int(input("enter a number : "))
if (i < 15):
    print("i is smaller than 15")
    print("i'm in if Block")
else:
    print("i is greater than 15")
    print("i'm in else Block")
print("i'm not in if and not in else Block")

number=int(input("Enter Number to check"))
if number%2==0 :
    print("even number")

else:
    print("odd number")
