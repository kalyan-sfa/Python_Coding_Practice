#Different data types example programs:
#<class 'int'>
print("1. int datatype")
age = 20 #Basic code with datatype int
age_1 = input("Enter your age: ") #Using input function
print(f"Required age is {age} and your age is {age_1}.") #Using f string

#<class 'float'>

print('2. Float datatype')
CGPA = 75.2 #Basic code with datatype float
CGPA_1 = float(input('Enter your CGPA: ')) #Using input function
print(f'Required CGPA is {CGPA} and your CGPA is {CGPA_1}.')
print(type(CGPA))

#<class 'str'>
print('3. String datatype')
Name = "Prabhas" #Basic code with datatype string
name = input("Enter you name: ") #Using input function
print(f'Required name is {Name} and your name is {name}.')
print(type(Name))

#<class 'bool'>
print("4. Boolean datatype")
is_number = True
print(type(is_number))

#<class 'None'>
value = None
print(type(value))
