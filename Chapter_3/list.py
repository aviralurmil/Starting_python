#Lists are mutable.
a=['aviral','urmil','abc','def',6678,True]
print(a[0])
print(a[1])
print(a[2])
print(a[3])
print(a[4])
print(a[5])

b=['Aviral',667,'samridhi',778,9.67]
b[2]='ayush'
print(b)

b.append('Apki bar 400 par.')
print(b)
#a list can be indexed just like a string.

number_list=[67,34,45,22,41,56,77777,454545,676767,69696969]
number_list.sort()
print(number_list)

number_list.reverse()
print(number_list)

list1=['aviral','bro',5647,7767,True,False]
list1.insert(1,'urmil')
print(list1)