#print name and city by string 
name = "Rahul"
city = 'Varanasi'

print(name)
print(city)

#string indexing  -1->n 
name = "Python"

print(name[0])
print(name[1])
print(name[2])
print(name[-1])

#string slicing 
name = "Python"

print(name[0:3])
print(name[2:5])
print(name[::-1])# nohtyp

#string method 
text = "hello python"

print(text.upper())#convert in upper case 
print(text.capitalize())#first char in upper 
print(text.replace("hello", "Hi"))#replace hello by hii
print(text.count("o"))#count occurence