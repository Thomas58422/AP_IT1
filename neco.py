unik = False
pokusy = 3
while pokusy > 0 and not unik:
    print("1 - prohledat stůl")
    print("2 - otevři dveře")
    print("3 - kouknout pod koberec")

    volba = input("co uděláš?")

    if volba == "1":
        print("našel jsi nůžky")
    elif volba =="2":
        kod =  input("zadej kod")
        if kod == "123":
            unik = True
        else:
          print("špatný kod") 
          pokusy = pokusy -1 
    elif volba =="3":
        print("nic tunení")
    else:
        print("neplatná možnost")

if unik == True:
    print("unikl jsi")
else:
    print("prohrál jsi")    