#wap to find the greatest in four numbers.

a1=int(input('Enter number 1:'))
a2=int(input('Enter number 2 :'))
a3=int(input('Enter number 3 :'))
a4=int(input('Enter number 4:'))

if (a1>a2 and a1>a3 and a1>a4 ):
    print("Number one is greater.")
elif (a2>a1 and a2>a3 and a2>a4 ):
    print("Number two is greater.")
elif (a3>a1 and a3>a2 and a3>a4 ):
    print("Number three is greater.")
elif (a4>a1 and a4>a3 and a4>a2 ):
    print("Number four is greater.")