while True:
    j=input("\n1 para taxa efetiva do menor período para o maior \n2 para taxa efetiva do maior período para o menor \n3 para taxa equivalente do periodo maior para o menor \n4 para equivalente com periodo maior \nSelecione a opção:")

    if j=="1":
        a=input("digite a taxa: ")
        k=input("tempo: ")
        a=float(a)
        k=float(k)
        b=((1+a/k)**k)-1
        print(b)
        
    if j=="2":
        a=input("digite a taxa: ")
        k=input("tempo: ")
        a=float(a)
        k=float(k)
        b=((1+a/(1/k))**(1/k))-1
        print(b)

    if j=="3":
        a=input("digite a taxa: ")
        k=input("tempo: ")
        a=float(a)
        k=float(k)
        b=((1+a)**k)-1
        print(b)

    if j=="4":
        a=input("digite a taxa: ")
        k=input("tempo: ")
        a=float(a)
        k=float(k)
        b=((1+a)**(1/k))-1
        print(b)
