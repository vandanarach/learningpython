print(help(str))

String concatenation:
#Let's try building a system that could ask for flavour, and the type of desert user wants
flavour=input("What flavour would you like ")
dessert_type=input("What type of dessert would you like ")
print("You have ordered", flavour+"-"+dessert_type)
vanilla-ice cream
String concatenation is just one of the way to manipulate a string

String Indexing and slicing:
Always remember that forward indexing starts with 0, and reverse indexing starts with -1.
We should also keep in mind the distinct feature of immutability that string data type provides, which means that once a string is created, it cannot be changed.

batch = "5 girls 3 boys in a class"
sliced_txt = batch[:8]
second_sliced_txt = batch[8:]
print(sliced_txt)
print(second_sliced_txt)


.lower()
.upper()
.rstrip("")
.lstrip("")
num.rstrip('#').lstrip('*')
