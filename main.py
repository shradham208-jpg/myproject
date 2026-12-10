# string is a data type in which we can store a data in a sigle and double and triple quotes
# single and double quotes are used to store a single line string and triple quotes are used to 
# store a multi line string 
# in a string we can store only one type of data which is string data type 
# the string data type is used to store a textual data in a python 
# the syntax of a string is 
a = " my name is shradha"
print(a)
print(type(a))
print(len(a)) 
print(a.strip())
print(a.upper())
print(a.lower())
print(a.isalpha())
print(a.isdigit())
print(a.isalnum())
print(a.capitalize())
print(a.title())
print("*"*30)
a = " my name is shradha"
b = 'AEIOUaeiou'
count = 0
for i in a:
    if i in b:
        count += 1
print(count)
print("*"*40)

string = 'Hi My Name is SHradha And my age is 27 AND birTH YEar is 2000'
count_upper = 0
count_lower = 0
for i in string:
    if i.isupper():
        count_upper += 1
    elif i.islower():
        count_lower += 1
print(count_upper)
print(count_lower)

print("*"*40)

string = 'hi my name is shradha'
b = {}

for i in string:
    count = 0
    for j in string:
        if i == j:
            count += 1
    b[i] = count  
print(b)

print("*"*40)
input = "programming"
a = ""

for i in input:
    if i not in a:
        a += i
print(a)
print("*"*40)
input = "aabbcccdddd"
d = {}
count = 0
highest = 0
second_highest = 0

for i in input:
    count = 0
    for j in input:
        if i == j:
            count += 1
        d[i] = count
for key,values in d.items():
    if values > highest:
        second_highest = highest
        highest = values
    elif values > second_highest and values != highest:
        second_highest = values
for key , value in d.items():
    if value == second_highest:
        print(key,value)
print("*"*40)        
       
sentence = "Python is very interesting language"   
word = sentence.split()
print(word)
longest = ""
for i in word:
    if len(i) > len(longest):
        longest = i
print(longest)

print("*"*40)
sentence = "Python is very interesting language"

word = sentence.split()
print(word)
shortest = word[0]
for i in word:
    if len(i) < len(shortest):
        shortest = i
print(shortest)
print("*"*40)

   
  




            



sentence = "python is easy and python is powerful"

word = sentence.split()
print(word)
d = {}
highest = 0
for i in word:
    if i in d:
        d[i] += 1
    else :
        d[i] = 1
for key,values in d.items():
  if values > highest:
      highest = values
for key, values in d.items():
    if values == highest:
       print(key,values) 