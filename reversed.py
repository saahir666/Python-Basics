# statement = "This is a sample statement."
# reversed_statement = statement[::-1]
# print(reversed_statement)

num = 376
rev = num %10
num = num // 10
rev = (rev*100) + ((num%10)*10)
num = num //10
rev = (rev)  + (num%10)
print(rev)



