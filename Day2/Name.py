name = input("Enter the string: ")

mid = len(name) // 2

firstpart = name[:mid]
secondpart = name[mid:]

print("First part:", firstpart)
print("Second part:", secondpart)