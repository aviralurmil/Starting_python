# .items method
marks= {
    'Harry': 100,
    'Aviral':99,
    'Ram': 34
}

print(marks.items())

# .keys function
print(marks.keys())

#.values function

print(marks.values())

#how to update a dictionary ? 

dimenssions = {
    "l":5 ,
    "b":4,
    "h":2
}

dimenssions.update({"h": 5})
print(dimenssions)

# .get function.
s=dimenssions.get("h")
print(s)

#diff. btw  dimenssions.get('h') and dimenssions['h']
# .get will return none if the value is not defined to the variable.
#the second one will return error