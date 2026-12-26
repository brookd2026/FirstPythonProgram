# spam = 0
# while spam < 5:
#     print('Hello, world.')
#     spam = spam + 1
#
# name = ''
# while name != 'david':
#     print('Please type your name')
#     name = input()
# print('Thank you!')
#
# while True:
#     print('Please type your name.')
#     name = input()
#     if name == 'david':
#         break
# print('Thank you')

# while True:
#     print('Who are you?')
#     name = input()
#     if name != 'Joe':
#         continue
#     print('Hello, Joe')
#     break

import random, sys

# for i in range(5):
#     print(random.randint(1, 10))
#
# print('My name is')
# for i in range(5,10):
#     print(f'Jimmy Five Times {i}')

while True:
    print('Type exit to exit.')
    response = input()
    if response == 'exit':
        sys.exit()
    print(f'You typed {response}')


