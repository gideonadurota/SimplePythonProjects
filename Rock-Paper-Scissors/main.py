import random
import sys

class RPS:
    def __init__(self):
        print('Welcome to the Rock Paper Scissors Game!')

        self.moves: dict = {'rock':'🪨', 'paper':'📃', 'scissors':'✂️'}
        self.valid_moves: list[str] = list(self.moves.keys())
        self.user_score: int = 0
        self.ai_score: int = 0

    def play_game(self):
        user_move: str = input('Rock, Paper or Scissors? ').lower()

        if user_move == 'exit':
            print('Thanks for playing!')
            sys.exit()
        if user_move not in self.valid_moves:
            print('Invalid move!')
            return self.play_game()

        ai_move: str = random.choice(self.valid_moves)

        self.display_moves(user_move, ai_move)
        self.check_moves(user_move, ai_move)

    def display_moves(self, user_move: str, ai_move: str):
        print('--------------')
        print(f'Your move: {self.moves[user_move]}')
        print(f'AI move: {self.moves[ai_move]}')
        print('--------------')

    def check_moves(self, user_move: str, ai_move: str):
        if user_move == ai_move:
            print('It\'s a draw!')
        elif user_move == 'rock' and ai_move == 'scissors':
            print('You win!')
            self.user_score += 1
        elif user_move == 'paper' and ai_move == 'rock':
            print('You win!')
            self.user_score += 1
        elif user_move == 'scissors' and ai_move == 'paper':
            print('You win!')
            self.user_score += 1
        else:
            print('AI wins')
            self.ai_score += 1

        self.check_scores(str(self.user_score), str(self.ai_score))

    def check_scores(self, user_score: str, ai_score: str):
        print(f'user wins: {user_score}')
        print(f'AI wins: {ai_score}')

if __name__ == '__main__':
    rps = RPS()

    while True:
        rps.play_game()