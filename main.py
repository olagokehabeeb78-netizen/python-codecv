#working with number data types
num = 20
price = 60.45
imaginary_num = 3 + 4j
print(type(num))
print(type(price))
print(type(imaginary_num))
#working with text data type

name = "Ademola"
number_txt = "10"
sentence = "i'm currently learning python at 0ic hub"
sentence2 = "we're going to concert next week"
sentence3 ='python is a good programming language'
print(type(name))
print(type(number_txt))
print(type(sentence))

#working with boolean data type
is_active = True
is_student = False

print(type(is_active))
print(type(is_student))

#working with list data type
lst = ["mango", 10, 25.45, 3 + 4j, True, "banana", False]
print(lst)
print(type(lst))

lst.append("pine-apple")
lst.pop(4)
print(lst)