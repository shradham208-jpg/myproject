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

string = "python is easy and python is powerful and python"

word = string.split()
print(word)
highest = 0
second_highest = 0
d = {}
for i in word:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1
for key,value in d.items():
    if value > highest:
      second_highest = highest
      highest = value
    elif value > second_highest and value != highest:
        second_highest = value
for key , values in d.items():
    if values == second_highest:
        print(key,":", values)
print("*"*40)
n = 1

while n <= 10:
    print(n)
    n += 1
print("*"*40)

string = 'swiss'

a = {}
for i in string:
    count = 0
    for j in string:
        if i == j:
          count += 1
          a[i] = count
for key,values in a.items():
    if values < 2:
        print(key,values)
        break
print("*"*40)
string = "programming"
d = {}


for i in string:
    count = 0
    for j in string:
        if i == j:
            count += 1
            d[i] = count
for key,values in d.items():
    if values > 1:
        print(key)
        break

print("*"*40)

def containsDuplicate(nums: list[int]) -> bool:

    for i in nums:
        count = 0
        for j in nums:
            if i == j:
                count += 1
        if count > 1:
           return True
        
    return False

num = [1,2,3,4,5]
result = containsDuplicate(num)
print(result)
print("*"*40)

def containsduplicate(num : list[int/str/bool/float]) -> bool:
       return len(num) != len(set(num))
        
num = [1,1,2,3,4,4,5,5]
result = containsduplicate(num)
print(result)
print("*"*50)
def twosum(nums:list[int],target:int)-> list[int]:
    for i in range(len(nums)):
        for j in range(i+1 , len(nums)):
            if nums[i] + nums[j] == target:
             return [i,j]

num = [1,1,2,3,4,4,5,5]
target = 7
result = twosum(num,target)
print(result)
print("*"*50)
def TwoSum(num:list[int],target : int)->list[int]:
    seen = {}
    for i in range(len(num)):
        required = target - num[i]
        if required in seen:
          return [seen[required],i]
        seen[num[i]] = i


num = [2,3,4,5,5,6,6,7,7]
target = 14
result = TwoSum(num,target)
print(result)
print("*"*50)
def first_unique(string : str ) -> int:
    d = {}
    for i in string:
        count = 0
        for j in string:
            if i == j :
                count += 1
        d[i] = count
    for key , value in d.items():
        if value == 1:
         return key 

string = 'swiss'
result = first_unique(string)
print(result)

# list

nums = [10, 20, 10, 30, 20, 40, 50]

#Output = [10, 20, 30, 40, 50]

def duplicate_find(nums: list[int]) -> list[int]:
   a = []
   for i in nums:
       if i not in a:
           a.append(i)
   return a 

result = duplicate_find(nums)
print(result)
print("*"*50)

def second_largest_number(nums:list[int])-> int:
    largest = float('-inf')
    second_largest = float('-inf')
    for i in nums:
        if i > largest:
            second_largest = largest
            largest = i
        elif i > second_largest and i != largest:
            second_largest = i
    return second_largest

nums = [20,30,40,1000,100,-29,-30,900,400,20000]
result = second_largest_number(nums)
print(result)
print("*"*90)

def second_smallest_number(nums:list[int])-> int:
    smallest = float('inf')
    second_smallest = float('inf')
    for i in nums:
        if i < smallest:
            second_smallest = smallest
            smallest = i
        elif i < second_smallest and i != smallest:
            second_smallest = i
    return second_smallest

nums = [1,2,3,4,-3,-2]
result = second_smallest_number(nums)
print(result)
print("*"*60)

def move_zero(nums:list[int])->list[int]:
    a = []
    b = []
    for i in nums:
        if i != 0:
            a.append(i)
        else:
            b.append(i)
    a.extend(b)
    return a

#nums = [0, 1, 0, 3, 12]
nums = [1, 1, 0, 2, 0]
result = move_zero(nums)
print(result)

#Output = [1, 3, 12, 0, 0]
print("*"*50)

def reverse_list(nums: list[int])-> list[int]:
    a = []
    for i in range(len(nums)-1,-1,-1):
        a.append(nums[i])
    return a

numbers = [1,2,3,4,5,7,6]
result = reverse_list(numbers)
print(result)
print('*'*80)
nums = [10, 20, 10, 30, 20, 10, 40]

# Output = {
#     10: 3,
#     20: 2,
#     30: 1,
#     40: 1
# }
def frequency_count(nums:list[int])-> dict:
    d = {}
    for i in nums:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    return d
# this is o(n)
def frequency_count(nums:list[int])->dict:
    d = {}
    for i in nums:
        count = 0
        for j in nums:
            if i == j:
                count += 1
        d[i] = count
    return d
# this is o(n2) method 

result = frequency_count(nums)
print(result)
print('*'*70)

nums = [4, 2, 4, 3, 2, 4, 2, 2]

def most_frequent(num:list[int])-> int:
    d = {}
    highest = 0
    result = 0
    for i in num:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    for key,value in d.items():
        if value > highest:
            highest = value
            result = key
    return result

result = most_frequent(nums)
print(result)
print('*'*90)
nums = [1, 2, 3, 2, 4, 5, 1, 6, 3]
def get_duplicate(num:list[int])->list[int]:
    a = []
    d = {}
    for i in num:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    for key,value in d.items():
          if value > 1:
           a.append(key)
    return a

result = get_duplicate(nums)
print(result)
print('*'*80)

nums = [5, 3, 4, 3, 5, 6, 4]
def find_first_repetatednumber(nums:list[int])->int:
    seen = set()
    for i in nums:
        if i in seen:
            print(i)
            break
        else:
            seen.add(i)
result = find_first_repetatednumber(nums)
print(result)
print('*'*80)
nums = [5, 3, 4, 3, 5, 6, 4]
def find_first_nonrepetatednumber(nums:list[int])->int:
    d = {}
    for i in nums:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    for key , value in d.items():
        if value == 1:
           return key
           
        
result = find_first_nonrepetatednumber(nums)
print(result)
print('*'*50)

list1 = [1, 2, 2, 3, 4, 5]
list2 = [2, 2, 4, 6, 7]

def common_element(nums1: list[int],nums2:list[int])-> list[int]:
    a = []
    for i in nums1:
        for j in nums2:
            if i == j and i not in a:
              a.append(i)
    return a

result = common_element(list1,list2) 
print(result)

print('*'*60)

def common_elements(nums: list[int],nums1: list[int])->list[int]:
    new_nums = set(nums)
    a = set()
    result = []
    for i in nums1:
        if i in new_nums and i not in a:
            a.add(i)
            result.append(i)
    return result

result = common_elements(list1,list2)
print(result)
print('*'*40)
nums = [1, 2,3, 5, 6]

def missing_number(nums:list[int])-> int:
    for i in range(1,7):
        if i not in nums:
            return i

        

result = missing_number(nums)
print(result)

nums = [2, 7, 11, 15]
target = 9

def find_pair(nums:list[int],target = int)-> list[int]:
    for i in range(len(nums)):
        for j in range(i+1,len(nums)):
            if nums[i]+nums[j] == target:
             return [nums[i],nums[j]]   
    

result = find_pair(nums,target)
print(result)

print('*'*50)
list1 = [1, 2, 2, 3, 4]
list2 = [2, 1, 3, 2, 4]
def common_frequency_element(nums1:list[int],nums2:list[int])-> bool:
    if len(nums1) != len(nums2):
        return False
    d = {}
    t = {}
    for i in nums1:
        if i in d:
            d[i] += 1
        else:
            d[i] = 1
    for j in nums2:
        if j in t:
            t[j] += 1
        else:
            t[j] = 1
    return d == t

                     
            
result = common_frequency_element(list1,list2)
print(result)  
    
print('*'*50)

list1 = [1, 2, 2, 3, 4]
list2 = [3, 4, 4, 5, 6]

# Expected output:
[1, 2, 3, 4, 5, 6]

def union(nums1: list[int],nums2: list[int])-> list[int]:
    seen = set()
    a = []
    for i in nums1 + nums2:
        if i not in seen:
            seen.add(i)
            a.append(i)
    return a

result = union(list1,list2)
print(result)
print('*'*50)
list1 = [1, 2, 3, 4, 5]
list2 = [2, 4, 6]

# Expected output:
[1, 3, 5]

def difference(nums1:list[int],nums2:list[int])-> list[int]:
    a = []
    for i in nums1:
        if i not in nums2:
            a.append(i)
    return a

result = difference(list1,list2)
print(result)
print('*'*50)
list1 = [1, 2, 3, 4, 5]
list2 = [2, 4, 6, 7]

# Expected output:
[1, 3, 5, 6, 7]

def symmetric_difference(list1: list[int],list2:list[int])->list[int]:
    set1 = set(list1)
    set2 = set(list2)
    a = []
    for i in list1:
        if i not in set2:
            a.append(i)
    for j in list2:
        if j not in set1:
            a.append(j)
    return a
result = symmetric_difference(list1,list2)
print(result)
print('*'*40)
nums = [4, 2, 4, 1, 2, 5, 1]

# Expected output:
[4, 2, 1, 5]

def remove_duplicates(nums:list[int])->list[int]:
    seen = set()
    a = []
    for i in nums:
        if i not in seen:
            a.append(i)
            seen.add(i)
    return a
result= remove_duplicates(nums)
print(result)
print('*'*50)
nums = [10, 20, 30, 40, 50]
k = 2
def move_numbers(nums:list[int],k:int)-> list[int]:
    a = []
    k = k%len(nums)
    for i in range(len(nums)-k,len(nums)):
        a.append(nums[i])
    for j in range(len(nums)-k):
            a.append(nums[j])
    return a
result = move_numbers(nums,k)
print(result)
print('*'*50)
list1 = [1, 3, 5]
list2 = [2, 4, 6]

# Output
[1, 2, 3, 4, 5, 6]
# tuple

numbers = (10, 20, 30, 40, 50)

print(numbers[0])
print(numbers[-1])
print(len(numbers))
print(numbers[2])
print(type(numbers))

print('*'*50)
data = (5, 10, 15, 10, 20, 10, 25)

print(data.count(10))
print(data.index(20))
print(data.index(10))
print('*'*50)
data = (10, 20, 30, 40, 50, 60)
print(data[1:4])
print(data[0:3])
print(data[::-1])
# Practice question:

# Isi tuple se:
# 1. (20, 30, 40) print karo.
# 2. (10, 20, 30) print karo.
# 3. (60, 50, 40, 30, 20, 10) print karo.

print('*'*40)
student = ("Shradha", 27, "Pune")
name,age,city = student
print(name)
print(age)
print(city)
print('*'*40)
student = ("Rahul", (80, 90, 85), "Pune")
# 1. Rahul print karo.
# 2. Marks wala tuple print karo.
# 3. 90 print karo.
# 4. Pune print karo.
print(student[0])
print(student[1])
print(student[1][1])
print(student[2])
print('*'*40)
a = (1, 2, 3)
b = (4, 5)
print(a+b)
print(a*3)
print('*'*40)
numbers = (5, 10, 15, 20)
a = list(numbers)
a.append(25)
numbers = tuple(a)
print(numbers)
print('*'*40)
numbers = (10, 20, 30, 40)
def sum_numbers(nums:tuple[int,...])->int:
    sum_number = 0
    for i in nums:
        sum_number += i
    return sum_number 
result = sum_numbers(numbers)
print(result)    

print('*'*40)
def even_numbers(nums: tuple[int,...])->list[int]:
    new_list = []
    for i in nums:
        if i%2 == 0:
            new_list.append(i)
    return new_list
numbers = (5, 10, 15, 20, 25, 30)

# Expected Output
[10, 20, 30]
result = even_numbers(numbers)
print(result)

numbers = (5, 10, 15, 20, 30)

# Expected Output
{
    "even": 3,
    "odd": 3
}

def even_odd(nums:tuple[int,...])-> dict[str,int]:
    d = {}
    counts = 0
    countd = 0
    for i in nums:
        if i % 2 == 0:
            counts += 1
            
        else:
            countd += 1
    d['even'] = counts
    d['odd'] = countd
    return d

result = even_odd(numbers)
print(result)
print('*'*40)
numbers = (15, 40, 10, 85, 25, 60)

# Expected Output
85

def max_number(nums:tuple[int,...])-> int:
    highest = float('-inf')
    second_largest = float('-inf')
    for i in nums:
        if i > highest:
            second_largest = highest
            highest = i
        elif i > second_largest and i != highest:
            second_largest = i

    print('highest',"=",highest)
    print('second_highest',"=",second_largest)
    
result = max_number(numbers)
print('*'*40)
t1 = (10, 20, 30, 40, 50)
t2 = (30, 40, 50, 60, 70)

# Expected Output
(30, 40, 50)
def common_elements(nums1:tuple[int,...],nums2:tuple[int,...])->tuple[int,...]:
    a = []
    for i in nums1:
        if i in nums2:
            a.append(i)
            
    return tuple(a)
result = common_elements(t1,t2)
print(result)

print('*'*40)

numbers = (10, 20, 10, 30, 20, 40, 50)

# Expected Output
(10, 20)
def duplicate_num(nums:tuple[int,...])->tuple[int,...]:
    d = {}
    a = []
    for i in nums:
        if i in d:
            d[i] += 1
        else: 
            d[i] = 1
    for key , value in d.items():
        if value > 1:
           a.append(key)
    return tuple(a)
              
result = duplicate_num(numbers)
print(result)
print('*'*70)

numbers = (10, 20, 10, 30, 20, 40, 50)

# Expected Output
30

def first_non_repeted(nums:tuple[int,...])-> int:
    d = {}
    for i in nums:
        if i in d:
            d[i] += 1
        else: 
            d[i] = 1
    for key,value in d.items():
        if value == 1:
            return key

result = first_non_repeted(numbers)
print(result)

numbers = (10, 20, 30, 40, 50)

# Expected Output
(50, 40, 30, 20, 10)

def reverse_list(nums:tuple[int,...])->tuple[int,...]:
    a = []
    for i in range(len(nums)-1,-1,-1):
        a.append(nums[i])
    return tuple(a)
result = reverse_list(numbers)
print(result)
print('*'*70)
# set
numbers = {10, 20, 30, 40}
numbers.add(50)
numbers.remove(20)
print(numbers)
print('*'*70)
numbers = {10, 20, 30, 40}
numbers.discard(20)
numbers.discard(100)
numbers.remove(10)
print(numbers)
# numbers.remove(100)
a = {5, 10, 15, 20, 25}
b = {15, 20, 25, 30, 35}
c = a.intersection(b)
print(a&b)
print(c)
d = a.union(b)
print(a|b)
print(d)
print(a.difference(b))
print(a-b)
print(a.symmetric_difference(b))
print(a^b)
print('*'*30)

import pydantic
print(pydantic.__version__)
from pydantic import BaseModel
from functools import reduce
employees = [
    {"name": "Shradha", "salary": 35000},
    {"name": "Kapil", "salary": 45000},
    {"name": "Siya", "salary": 5000},
    {"name": "Jiya", "salary": 40000}
]
largest = 0
name = ""
for i in employees:
    for key,value in i.items():
        if key == 'salary' and value > largest:
            largest = value
            name = i['name']
           
print("name:", name , "salary:",largest)

result = reduce(lambda x , y : x if x['salary']> y['salary'] else y,employees)
print("name:",result['name'],'salary:',result['salary'])

numbers = [12, 5, 18, 7, 24, 9, 30, 15]

result = map(lambda x: x**2 , filter(lambda x: x%2 == 0 ,numbers))
print(list(result))

numbers = [10, 15, 20, 25, 30, 35, 40, 45]

# 1. filter() se 20 se greater numbers select karo.
# 2. Filter ka result list mein store karo.
# 3. map() se selected numbers ko 3 se multiply karo.
# 4. Final result bhi list mein store karo
result = list(map(lambda x: x*3,filter(lambda x : x> 20 , numbers)))
print(result)
result1 = list (filter(lambda x : x > 20,numbers))
result2 = list(map(lambda x: x*3,result1))
print(result1)
print(result2)

numbers = [
    [10, 15],
    [20, 25, 30, 35],
    [40, 45, 50],
    [55]
]
from itertools import chain
result = list(map(lambda i : list(map(lambda x : x**2,
                                      filter(lambda x : x %2 == 0 , i))),
         numbers))
result = list(chain.from_iterable(result))
print(result)

students = [
    {"name": "Shradha", "marks": [75, 85, 90]},
    {"name": "Kapil", "marks": [40, 55, 60]},
    {"name": "Siya", "marks": [80, 95, 70]},
    {"name": "Jiya", "marks": [30, 45, 50]}
]

result = list(map(lambda i: i['name'],
         filter(lambda i :all(x >= 60 for x in i['marks'])
             ,students)))
                  
print(result)

employees = [
    {"name": "Shradha", "skills": ["Python", "SQL"]},
    {"name": "Kapil", "skills": ["Java", "HTML"]},
    {"name": "Siya", "skills": ["Python", "JavaScript"]},
    {"name": "Jiya", "skills": ["HTML", "CSS"]}
]

result = list(map(lambda i : i['name'],filter(lambda i : any(x in ( 'Python','SQL') 
                        for x in i['skills']),employees)))
print(result)
employees = [
    {"name": "Shradha", "salary": 35000, "experience": 2},
    {"name": "Kapil", "salary": 45000, "experience": 5},
    {"name": "Siya", "salary": 55000, "experience": 4},
    {"name": "Jiya", "salary": 40000, "experience": 1},
    {"name": "Rahul", "salary": 60000, "experience": 7}
]
# filter(), map() aur reduce() ka use karke:
# 1. Sirf un employees ko select karo jinka experience 3 years ya usse zyada hai.
# 2. Unki salaries par 10% increment apply karo.
# 3. reduce() se increment ke baad wali salaries ka total calculate karo.

result = reduce(lambda x, y : x+y, map(lambda i : i['salary'] * 1.10 
        , filter(lambda i : i['experience'] >= 3 , employees)))
print(result)

a = 5
def temp():
    a = 3
    a += 1
    print(a)

temp()
print(a)

a = 5
def temp():
    global a 
    a = 3
    a += 1
    print(a)

temp()
print(a)

a = 5
def temp():
    global a
    a += 1
    print(a)

temp()
print(a)

a = [1,2,3,45]
print(max(a))
b = [2,3,5,6,6]
print(max(b))
# def max():
#     print('a')
# print(max(a)) 

b = [2,3,5,6,6]
print(max(b))
# def outer():
#     def inner():
#         print('hello')
#     inner()
#     print('shradha')
# outer()
# print('how are you')

def outer():
    def inner():
        print(a)
        print('hello')
    inner()
    print('shradha')
outer()
print('how are you')

print('*'*80)

def outer():
    print('hello')
    def inner():
        print('shradha')
    inner()
    print('*')
    def inner1():
        print('kapil')
    inner1()
    print('**')
    def inner2():
        print('hande')
    inner2()
    print('hii')
outer()
print('bea')

def outer():
    a = 2
    def inner():
        nonlocal a
        a += 2
        print('inner',a)
    inner()
    print("outer",a)
outer()
print('hello')

# umhe ek Employee model banana hai.

# Requirements:
# 1. name should be str.
# 2. age should be int.
# 3. salary should be float.
# Do tests karo:
# - Valid input: name="Ram", age="25", salary="35000"
# - Invalid input: name="Ram", age="Twenty", salary="abc"
from pydantic import ValidationError , Field
class Employee(BaseModel):
    name : str
    age : int
    salary : float


# valid input
a = Employee(name = 'shradha',age = 26 , salary = 290000.30)
print(a)

try:
    print(Employee(name = '27',age = '26',salary = 2000))
except ValidationError as e:
    print(e)

try :
    print(Employee(name = 27,age = 26 ,salary = 2000))
except ValidationError as e :
    print(e)

class Employees(BaseModel):
    name : str = Field(pattern= r'^[A-Za-z]+$')
    classes : str = Field(pattern = r"^[A-Za-z]+$")
    age : int = Field(strict = True)

object1 = Employees(name = 'shradha',classes = 'AIML',age = 27)
print(object1)

try:
    print(Employees(name = '24',classes = '30',age = 27.9))
except ValidationError as e:
    print(e)