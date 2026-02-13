products = [4500, 5200, 15000, 800, 3000, 9000, 12000, 7000, 400, 6000]
amount = int(input("Enter the amount you want to spend:"))
total = sum(products)

if total >= 10000: 
    discount_rate =  0.20 
elif total >= 5000: 
    discount_rate =  0.10 
else: 
    discount_rate = 0 
    
discount_amount = total * discount_rate
final = total - discount_amount
    
print ("total price:", total)
print ("discount price:", discount_rate * 100,"%")
print ("final price after discount:", final)
print ("you saved:", discount_amount)
print ("thank you for shopping with us!")