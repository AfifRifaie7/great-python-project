# local and global variable
# call the greet() to run the code

# people: str = 'Afif'              # gloabl variable (avoid)

# def greet():
#     people: str = 'Afif'            # local variable (preferable)
#     print(f'Hello, {people} !')

# greet()

def greett(name: str=2):                 # The part =2 means that if i call the function without providing an argument, the name variable will default to the integer value 2. # its not refraining limit to 2
    print(f'Hello {name}!')

greett(5)                                # name is parameter, 5 is argument
greett('Afif')
#greet(afif)                             # you must wrap it in quotes. If you don't, Python assumes you are referring to a variable.


def greet(name: str, language: str, default: str = 'Hello'):
    if language == 'it':
        print(f'Ciao, {name}')
    else:
        print(f'Hello, {name}')

greet('Afif', language='mas')           # 'Afif' is normal argument, language= is a keyword argument. Normal argument must be infront