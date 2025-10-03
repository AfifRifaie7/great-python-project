# def get_lenght(text: str) -> int:                               # text is a parameter (placeholder). function expects to receive a value for when it's called.
#     print(f'Getting the length of: "{text}"...')                # It doesn't hold any actual value yet; it's just a name for whatever gets passed in.
#     return len(text)

# name: str = 'Afif'                                              # name is argument
# print(get_lenght(name))


# def make_upper(text: str) -> str:
#     return text.upper()

# name: str = 'Afif'
# print(make_upper(name))

# def make_upper(text: str) -> str:
#     return text.upper()

# print(make_upper('Farah'))


# # no return

def with_return(text):
    print(f'Inside with_return: "{text}"')
    return len(text)  # Returns the length

def without_return(text):
    print(f'Inside without_return: "{text}"')
    # No return here, so it defaults to None

name = 'Afif'

result1 = with_return(name)
print(f'Result from with_return: {result1}')

result2 = without_return(name)
print(f'Result from without_return: {result2}')