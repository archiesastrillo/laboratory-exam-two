# lottery_game.py
import random

class LotteryGame:
    def __init__(self):
        self.winning_numbers = set(random.sample(range(1, 61), 6))

    def check_prize(self, player_numbers: list[int]):
        player_set = set(player_numbers)
        matches = len(self.winning_numbers.intersection(player_set))

        if matches == 6:
            prize = 1_000_000
        else:
            prize = matches * 1000

        return {
            "Winning Numbers": sorted(self.winning_numbers),
            "Player Numbers": sorted(player_set),
            "Matches": matches,
            "Prize": f"₱{prize:,}"
        }


if __name__ == "__main__":
    print(" Welcome to the 6/60 Lottery Game ")
    print("Pick 6 numbers between 1 and 60.")

    player_nums = []
    while len(player_nums) < 6:
        try:
            num = int(input(f"Enter number {len(player_nums)+1}: "))
            if 1 <= num <= 60:
                if num in player_nums:
                    print("You already picked this number. Try another.")
                else:
                    player_nums.append(num)
            else:
                print("Number must be between 1 and 60.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    game = LotteryGame()
    result = game.check_prize(player_nums)

    print("\n--- Lottery Results ---")
    print(f"Winning Numbers: {result['Winning Numbers']}")
    print(f"Your Numbers:   {result['Player Numbers']}")
    print(f"Matches:        {result['Matches']}")
    print(f"Prize:          {result['Prize']}")