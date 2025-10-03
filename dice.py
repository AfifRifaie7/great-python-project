import random # random numbers

def roll_dice(amount: int=2) -> list[int]:                              # type hint/annotation amount parameter must be integer 2 # get values back in a list 
    if amount <= 0:
        raise ValueError
    
    rolls: list[int] = []                               # Creates an empty list to store the dice results. The type hint (list[int]) says it'll hold integers.
    for i in range(amount):                             # A loop that runs amount times (e.g., if amount=3, it loops 3 times). i is just a counter (0, 1, 2)—you don't really use it here, but it's required for range().
        random_roll: int = random.randint(1,6)          # generates a random integer between 1 and 6 (inclusive)—perfect for a standard die.
        rolls.append(random_roll)                       # Stores it in random_roll
    
    return rolls

def get_dice_sum(rolls: list[int]) -> int:
    return sum(rolls)

def main():
    while True:
        try:
            user_input: str = input('How many dice would you like to roll: ')
            
            if user_input.lower() == 'exit':
                print('Thanks for playing!')
                break
            
            rolls = roll_dice(int(user_input))
            print(*roll_dice(int(user_input)), sep=', ')
            print(f"Sum: {get_dice_sum(rolls)}")
            print(f'Total {get_dice_sum(rolls)}')
            
        except ValueError:
            print('Please enter a valid number')

        

if __name__ == '__main__':
    main()


