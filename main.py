#Q.1 Filter Adults and Map Names---------------

people = [
    {'name': 'BAPU', 'age': 25},
    {'name': 'DEEPAK', 'age': 10},
    {'name': 'MONTY', 'age': 30},
    {'name': 'VIJAY', 'age': 8}
]

adults = filter(lambda person: person['age'] >= 18, people)

names = map(lambda person: person['name'], adults)

result = list(names)
print(result)

#Q.2 Multiply All Numbers Together---------------------

from functools import reduce
numbers = [2, 3, 4]
answer = reduce(lambda x, y: x * y, numbers)
print(answer)

#Q.3 Square of Even Numbers Only-------------------------

numbers = [1, 2, 3, 4, 5, 6]
is_even = lambda x: x % 2 == 0
result = [num * num for num in numbers if is_even(num)]
print(result)

#Q.4 abc Is This a Number?-------------------

is_number = lambda s: s.isdigit()

print(is_number("123"))
print(is_number("Hello")) 
print(is_number("12.5"))  

#Q.5 Get Year, Month, Day from a Date

from datetime import datetime
my_birthday = datetime(2015, 6, 15)
get_parts = lambda date: (date.year, date.month, date.day)

print(get_parts(my_birthday))

#Q.6  Fibonacci Numbers (0, 1, 1, 2, 3, 5, 8...)

def fibonacci(n):
    result = [0, 1]  
    for i in range(n - 2):  
        next_number = result[-1] + result[-2]  
        result.append(next_number)  
    return result[:n]  

print(fibonacci(10))  