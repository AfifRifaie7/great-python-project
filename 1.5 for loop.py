# text: str = 'Hello'

# for i in range (4):
#     print(f'Afif {text}')


people: list[str] = ['Bob','James','Maria']

# for person in range(4):
#     print(people)

for person in people:
    if len(person) > 4:
        print(f'{person} Has long name')
    else:
        print(f'{person} Has short name')
