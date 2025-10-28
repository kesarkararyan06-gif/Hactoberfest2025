height = int(input())
age = int(input())

if height > 140:
    if age > 12:
        print ("Can ride alone", 300, sep = "\n")
    elif 5 <= age <= 12:
        print ("Must ride with Adult", 200, sep = "\n")
    elif age < 5:
        print ("Not Allowed")

elif 120 <= height <= 140:
    if age >= 5:
        print ("Must ride with Adult", 200, sep = "\n")
    else:
        print ("Not Allowed")

elif height < 120:
    print ("Not Allowed")
