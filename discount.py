# if we sale 20 products on different prices if user buy 5000 rupees product give him 10% discount if user buy 10000 rupees product give him 20% discount ..
products = [4500, 5200, 15000, 800, 3000, 9000, 12000, 7000, 400, 6000]
total = sum(products)

if total >= 10000: 
    discount_price = total * 0.20 
elif total >= 5000: 
    discount_price = total * 0.10 
else: 
    discount_price = 0 
    
discount_amount = total * discount_price
final = total - discount_amount
    
print ("total price:", total)
print ("discount price:", discount_price * 100, "%")
print ("final price after discount:", final)
print ("you saved:", discount_amount)
print ("thank you for shopping with us!")