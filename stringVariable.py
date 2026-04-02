# https://medium.com/@epreethi1996/strings-in-python-6ee0e5d46f87
# https://unstop.com/blog/python-variable
from enum import nonmember

name = "sited"

# single character access
print(name[2])
print(name[-2])

#multiple character access : this is called SLICING
# Syntax: variable_name[start index: end index] end index is (n-1)
print("############## slicing###########")
print(name[0:3])
print(name[-3:-1])
print(name[0:])
print(name[-1:])
print(name[::-1]) #reverse the string

# Length of string
print("length of string:"+ str(len(name)) )

# concat two string
x ="str"
print(x+x)
print(x*3) # this is for duplicate a string

# ------------- STRING METHODS--------------

# 1.Upper case -- original string will not change
print(x.upper())

# 2. Lower case
last_name="Yadav"
print(last_name.lower())

# 3:capitalize():  It converts only the first character into upper case and the rest into lower case. If the first character is not an alphabet, then it will not capitalize.
print("************ Capitalize **********")
y = "abcd"
print(y.capitalize())
z="ABHINANDAN yadav"
print(z.capitalize())
#4:swapcase(): It converts all the lowercase letters into uppercase letters and vice versa.
p="asasQWWEaas"
print(p.swapcase())

# 5 title: It converts the first letter of every word in the string into uppercase. It will convert even if the first letter is not an alphabet.
q= "mickey mouse"
print(q.title())

# 6count: It counts the number of times a particular character or a sequence of characters occurred inside a string.
count_str = "abmn1mn1mn1mn1mn1"
print(count_str.count("mn"))
print(count_str.count("a"))
print(count_str.count("mn", 2,4))

# 7: find  It is used to find the index value of the character at the first instance. If we want the index of alphabets in between the string, then we can give starting index and ending index. If the character is not present inside a string, then it will return a value ‘-1’.
find_str = "monologue juice"
print(find_str.find("j"))
print(find_str.find("juice1"))
print(find_str.find("e",10)) #//index of first occurence after 10th index

# 8 index:  It is used to find the index value of a character in a string. It will give an error (value error) when the character is not present in the string.
print(find_str.index("e"))
# print(find_str.index("w"))

# 9 startWith:  It will check whether the string starts with a specific value or not, if it is then it will give the output as True. If it does not start with that character, then it will give the output as False. Returns only a boolean value.
print(find_str.startswith("e"))
print(find_str.startswith("m"))

# 10. endswith(): It will check whether the string ends with a specific value or not, if it is then it will give the output as True. If it does not end with that character, then it will give the output as False.

print(find_str.endswith("m"))
print(find_str.endswith("e"))

# 11. isupper() : it checks whether all the alphabets in a string are uppercase or not. If they are in uppercase, it will output as True or else False.
print("-----------11: isupper-----------")

print(find_str.isupper())
print(find_str.upper().isupper())

# 12. islower() : It checks whether all the alphabets in a string are lowercase or not. If they are in lowercase, it will output as True or else False.
print("-----------12: islower-----------")

print(find_str.isupper())
print(find_str.lower().isupper())

# 13. isidentifier() : It checks whether the given string can be used as an identifier (variable name). It gives output in True or False.

print("-----------13: isIdentifier-----------")
iden_str ="abhinandan"
iden_str_new ="abhinandan yadav"
print(iden_str.isidentifier())
print(iden_str_new.isidentifier())

# 14. isalpha() : It checks whether the given string contains only alphabets. If yes, returns True. Else, returns False.

alpha_str ="summ"
alpha_str_new ="summ yadav"
alpha_str_new_new ="sdsd12"
print("-----------14: isalpha-----------")
print(alpha_str.isalpha())
print(alpha_str_new.isalpha())
print(alpha_str_new_new.isalpha())

# 15. isdigit(): It checks whether the given string contains only numeric (integer only) values or not. It gives the output in True or False.
print("-----------15: isdigit-----------")
digit_str ="3232"
digit_str_new ="3232 yadav"
print(alpha_str.isdigit())
print(digit_str.isalnum())
print(digit_str_new.isdigit())


# 16. isalnum() : It checks whether the given string contains both numbers and alphabets or not. It gives the output in True or False.
print("-----------16: isalnum-----------")
alnum_str="abhindan123"
print(digit_str_new.isalnum())
print(alnum_str.isalnum())

# 17. istitle(): It checks whether each word in the string has the first alphabet in uppercase and the rest in lowercase. It gives the output in True or False.
print("-----------17: istitle-----------")
title_str ="Abhinandan"
title_str_new ="Abhinandan yadav"
title_str_new_new ="Abhinandan Yadav"
title_str_new_new_new ="abhinandan"
print(title_str.istitle())
print(title_str_new.istitle())
print(title_str_new_new.istitle())
print(title_str_new_new_new.istitle())

# 18. split() : It splits the entire string into a sub-string. We have to mention the condition for splitting the string by using which we want to split the string. The default separator will be space. Separators are those by using which we can separate.

print("-----------18: split-----------")
x="indiana Joned"
print(x.split())
print(x.split(","))
print(x.split("a"))
print(x.split("and"))

# 19. strip() : It removes any white space(default) or a string we mention from the starting and ending of a string but not in between. It will consider the sequence of characters.
y=" asasas"
z =" asasasasas "
print("-----------19: split-----------")
print(y.strip())
print(z.strip())

# 20. replace() : It replaces a single or sequence of characters inside a string and returns a string. We cannot replace multiple characters at a time. If we want to convert multiple characters, we need to write multiple times.
print("-----------20: replace-----------")
x= "minni"
print(x.replace("min",""))
print(x.replace("min","2"))

# 21. ord() : Gives the ASCII value of any character. As the machine cannot understand the characters. So each character has an ASCII value.
print("-----------21: ord-----------")
print(ord('a'))
print(ord('b'))
print(ord('c'))

# 22. char() : Gives the character of a numerical value.

print("-----------22: char-----------")
print(chr(ord('a')))
print(chr(ord('b')))
print(chr(87))

# 23. bin() : It converts numbers to binary numbers.
print("-----------23: bin-----------")

print(bin(87))
print(hex(87))
print(oct(87))


# 24. maketrans() : It creates a mapping table by using ASCII values. The output will be a mapping table.
print("-----------24: maketrans-----------")

txt = "Hello Sam!"
mytable = str.maketrans("S", "P")
print( str.maketrans("S", "P"))
print(txt.translate(mytable))

# 25. translate(): It translates the mapping table and gives the output.
print("-----------24: translate-----------")

x ="sdsdsdsds"
table= x.maketrans("s", "@")
print(table)
print(x.translate(table))

# 26. partition() : It splits the string into three parts. It will only split at the first occurrence of the separators.

print("-----------26: partition-----------")
x="hellloo";print(x.partition("l")) #//split only at first occurance
print(x.partition("oo"))


s = "hello abhinandan\n"
print(str(s))   # readable
print(repr(s))  # developer-friendly
print(s[::-1])
print('abhinandan' in s)

a = "python"
b = "python"
print(a is b) # May be True or False (memory)

path = r"C:\new\test"

print(path)
print(type("hggh"))









