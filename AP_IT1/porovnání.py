x = int(input("zadejte první číslo"))
y = int(input("zadejte druhé číslo"))
if x > y:
    #print(x," je větší než " + ,y) 
    #print(str(x) + " je větší než " + str(y)) možnost přetypování z integer na string
    print(f"{x} je větší než {y}")
elif x == y:
     print("zadaná čísla jsou stejná")
else:
     print(f"{y} je větší než {x}")
