print('Input name')
name = input()
if name == 'Mary':
    print('Hello Mary')
print('Input password')
pwd = input()
if pwd == 'swordfish':
    print('Access granted.')
elif pwd != 'alice':
    print('You are not Alice, kiddo.')
else:
    print('Wrong password.')