password = input('Enter password:')

if password <= str(9):
    print('too weak!')
    if not  password  == "!" :
        print('not allowed')
    else:
        print('must contain letters, numbers and symbols')
elif password >= str(9):
    print('High')
    if  password == str(9):
        print('medium') 
    else:
        print('strong')
if password >= str(9) or password == str(9):
    print('Good securty practice')
elif len(password) == str(9) and password.isdigit():
    print('Allowed')
else:
    print('must be 9 digits or Higher')

