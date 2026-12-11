if 10 > 5:
    print("10 is greater then 5")

x = 5
y = "Hello, World!"

# This is a comment
print("Hello, World!")

fruits = ['apple', 'banana', 'cherry']
print(fruits[1])
fruits.append('orange')

thistuple = ('apple','banana','cherry')
print(thistuple[1])

thisset = {'apple','banana','cherry'}
print('banana' in thisset )

thisdict = {
    'brand': 'Ford',
    'model': 'Mustang',
    'year': 1964
}
print(thisdict['model'])

def greet(name):
    return 'hello, ' + name

message = greet('Alice')
print(message) 

def greet2(name, greeting ='hello'):
    return greeting + ', ' + name

message = greet2('Alice', 'Hao')
print(message)

print(greet2(name = 'Bob',greeting='Hi'))

def make_smoothie(*fruits):
    for fruit in fruits:
        print('adding: ',fruit)

make_smoothie('apple','banana','cherry')

double = lambda x: x*2
print(double(5))

del x
try:
    print(x)
except NameError:
    print('Variable x is not defined')
except:
    print('Something else went wrong')