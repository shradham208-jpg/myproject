# Sabse pehle ye fields define karo:
# 1. customer_id – UUID
# 2. name – String, only alphabets and spaces, frozen.
# 3. age – Integer, greater than 18 and less than 100.
# 4. date_of_birth – Date, frozen.
# 5. email – EmailStr.
# 6. phone – String, exactly 10 digits.
# Model configuration:
# - strict=True
# - validate_assignment=True
# - extra='forbid'
from pydantic import BaseModel , ConfigDict, Field,EmailStr,model_validator,ValidationError
from uuid import UUID ,uuid4
from datetime import datetime , date
class Customer(BaseModel):
    model_config = ConfigDict(strict = True , validate_assignment= True ,
                              extra = 'forbid')
    Customer_id : UUID = Field(default_factory= uuid4,frozen = True) 
    FullName : str = Field(pattern = r"^[A-Za-z ]+$",frozen= True )
    Age : int = Field(gt = 18 , lt = 100 , frozen= True)
    Date_of_Birth : date = Field(frozen= True)
    Email : EmailStr
    Phone : str = Field(max_length= 10 , min_length= 10,pattern= r"^[0-9]+$")
    @model_validator(mode = 'after')
    def check_age(self):
        today = date.today()
        actual_age = today.year - self.Date_of_Birth.year 
        if (today.month,today.day) < (
            self.Date_of_Birth.month ,
            self.Date_of_Birth.day
        ):
            actual_age -= 1
        if self.Age != actual_age:
            raise ValueError('age is not matched to the date of birth')
        return self

Customer1 = Customer(FullName = 'Shradha Subhashrao Malipatil',
                     Age = 26 , Date_of_Birth = date(2000,7,12), Email = 'shradham208' \
                     '@gmail.com',Phone = '9226323463')
print(Customer1)

customer2 = Customer(FullName= 'Kapil Sambhajirao Hande',
                     Age = 29 , Date_of_Birth = date(1997,5,7),
                      Email = 'Kapil123@gmail.com',
                      Phone = '8390924792')
print(customer2)

try:
    print(Customer(FullName= 'Kiran Subhashrao Malipatil',
                   Age = 30,Date_of_Birth= date(1996,8,2),
                   Email = 'kiran23@gmail.com',
                   Phone = '7972469436'))
except ValidationError as e:
    print(e)


print(Customer1.Date_of_Birth)
print(Customer1.model_dump_json(indent = 4))
print(customer2.model_dump_json(indent = 5))
print(Customer1.model_dump_json(indent = 2))

import json
data = Customer1.model_dump_json(indent = 4)
print(data)
customer_data = json.loads(data)
print(customer_data['FullName'])
print(customer_data['Date_of_Birth'])

data = customer2.model_dump(mode = 'json')
print(type(data))
print(data)
print(data['FullName'])

print(customer2.model_dump(mode = 'json'))
print(customer2.model_config)
print(customer2.check_age)
print(customer2.FullName)
# print(customer2['FullName'])

import sqlite3

connection = sqlite3.connect("banking.db")

print("Database connected successfully!")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS customers (
    customer_id TEXT PRIMARY KEY,
    full_name TEXT,
    age INTEGER,
    date_of_birth TEXT,
    email TEXT,
    phone TEXT
)
""")

# connection.commit()

# print("Customer table created successfully!")
# cursor = connection.cursor()

# customer_data = customer2.model_dump(mode='json')

# customer_data = customer2.model_dump(mode = 'json')

# cursor.execute(
#     """INSERT INTO customers
#     (customer_id,Full_Name,Age,Date_of_Birth,Email,Phone)
#     values(?,?,?,?,?,?)
#     """
# ,(customer_data["Customer_id"],
#   customer_data['FullName'],
#   customer_data['Age'],
#   customer_data['Date_of_Birth'],
#   customer_data['Email'],
#   customer_data['Phone']))
# connection.commit()

# print("Customer saved successfully!")
# cursor.execute("""
#     SELECT * FROM customers
# """)

# customers = cursor.fetchall()

# for customer in customers:
#     print(customer)

# customer_data1 = Customer1.model_dump(mode = 'json')

# cursor.execute(
#     """ INSERT INTO customers
#     (Customer_id,Full_name,age,date_of_birth,email,phone)
#     values(?,?,?,?,?,?)
# """,(
#     customer_data1['Customer_id'],
#     customer_data1['FullName'],
#     customer_data1['Age'],
#     customer_data1['Date_of_Birth'],
#     customer_data1['Email'],
#     customer_data1['Phone']
# )
# )
# connection.commit()
# print('Customer_Data inserted successfully!')

# cursor.execute(
#     """
# select * from customers
# """
# )
# customers = cursor.fetchall()
# for customer in customers:
#     print(customer)
# print("*"*40)

# cursor.execute("""
#     DELETE FROM customers
#     WHERE email = ?
# """, ('Kapil123@gmail.com',))

# connection.commit()

# print("Kapil records deleted successfully!")

# cursor.execute(
#     """
# DELETE FROM customers
# WHERE email = ?
# """ ,('shradham208@gmail.com',))
# connection.commit()
# print('shradha record deleted successfully')
from enum import Enum
from pydantic import ValidationError

class Department(Enum):
    HR = 'hr'
    IT = 'it'
    MANAGER = 'manager'
class Employee(BaseModel):
    model_config = ConfigDict(use_enum_values = True)
    department : Department

obj1 = Employee(department = 'hr')
print("obj1=",obj1)
obj1.department = 'it'
print("obj1=",obj1)
print(type(obj1))

try:
    obj2 = Employee(department = 'shradha')
    print(obj2)
except ValidationError as e:
    print(e.errors()[0]['msg'])

class Employees(BaseModel):
    model_config = ConfigDict(frozen = True)
    HR : str = 'hr'
    IT : str = 'it'

obj1 = Employees(HR = 'hr',IT = 'it')
print(obj1)
# obj1.HR = 'SHRADHA'
print(obj1)

try:
    obj2 = Employees(HR = 'shradha',IT = 'kapil')
    print(obj2)
except ValidationError as e:
    print(e.errors()[0]['msg'])

class Product(BaseModel):
    model_config = ConfigDict(validate_default= True)
    name : str = 'shradha'
    age : int = 'twenty six'

obj1 = Product(name = 'kapil',age = 26)
print(obj1)
# obj2 = Product()


# print(obj2)

class Pen(BaseModel):
    model_config = ConfigDict(coerce_numbers_to_str= True)
    penname : str 
    penprice : str

obj1 = Pen(penname = 'marker', penprice= 40)
print(obj1)
print(type(obj1.penprice))

class Student(BaseModel):
    name : str 
    age : int

student1 = Student(name = 'shradha',age = '23')
print(student1)

student_info = {
    'name' : 'shradha',
    'age' : 27,
    'class': "AIMl Batch 2027",
    'city' : 'nanded'
}
print(student_info)
s = {**student_info}
print(s)

student2 = Student(**student_info)
print(student2)
print("_"*40)

class Product(BaseModel):
    name : str
    price : float

product_list = { 
    'product_name' : 'brightpen',
    "price" : 27
}
try:
   obj1 = Product(**product_list)
   print(obj1)
except ValidationError as e:
    for error in e.errors():
        print(error['loc']," ",error['msg'])

print("_"*40)

class BANKING(BaseModel):
    name : str
    age : int
    city : str

banking_data = {
    'name' : 26,
    'age' : 'shradha',
    'banking_city' : 'nanded'
}

try :
    obj1 = BANKING(**banking_data)
    print(obj1)
except ValidationError as e:
    print('error_count:', e.error_count() )
    for err in e.errors():
        print(err['loc']," ", err['msg'],
              " ", err['input']," ",
              err['type'],
              " ",err['url'])

class Product(BaseModel):
    product_id : int
    name : str
    price : float
    in_stock : bool

obj1 = Product(product_id = "50",name = "Laptop" ,price = "199.99",
 in_stock = "1")
print(obj1)

print(type(obj1.in_stock))
print(type(obj1.name))
print(type(obj1.price))
print(type(obj1.product_id))