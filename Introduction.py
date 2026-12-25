# from DoSomething import print_me
from dosomething import print_me, Greeter

def greet(name):
    print(f'What up: {name}?')
    print('Hello world!')
    print('What is your name?') # ask for their name
    myName = input()
    print('It is good to meet you, ' + myName)
    print('The length of your name is:')
    print(len(myName))
    print ('What is your age?') # ask for their age
    myAge = input()
    # print('You will be ' + str(int(myAge) + 1) + ' in a year')
    print(f'You will be {str(int(myAge) + 1)} in a year')

def print_greeting():
    # p = dosomething.Greeter()
    # print(p.welcome('Jake White'))
    # dosomething.print_me('Johnson Michaels')
    print_me('Tanya')
    print(Greeter().welcome('mike'))
    greet('David')

print_greeting()


