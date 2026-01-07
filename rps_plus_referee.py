from typing import Dict, Optional
import random
from dataclasses import dataclass, field


@dataclass
class GameState:
    round_number: int = 0
    user_score: int = 0
    bot_score: int = 0
    user_bomb_used: bool = False
    bot_bomb_used: bool = False
    game_over: bool = False



def validate_move(move: str, bomb_used: bool) -> bool:
    valid_moves = ["rock", "paper", "scissors", "bomb"]
    if move not in valid_moves:
        return False
    if move == "bomb" and bomb_used:
        return False
    return True


def resolve_round(user_move: str, bot_move: str) -> str:
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    if rules[user_move] == bot_move:
        return "user"
    return "bot"


def update_game_state(
    state: GameState,
    user_move: str,
    bot_move: str,
    winner: str
) -> GameState:
    state.round_number += 1

    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    if winner == "user":
        state.user_score += 1
    elif winner == "bot":
        state.bot_score += 1

    if state.round_number >= 3:
        state.game_over = True

    return state



class RPSPlusRefereeAgent:
    def __init__(self):
        self.state = GameState()

    def explain_rules(self):
        print(
            "Rules (Best of 3):\n"
            "• Moves: rock, paper, scissors, bomb\n"
            "• Bomb beats everything (use once)\n"
            "• Bomb vs Bomb = draw\n"
            "• Invalid input wastes the round\n"
        )

    def bot_move(self) -> str:
        moves = ["rock", "paper", "scissors"]
        if not self.state.bot_bomb_used:
            moves.append("bomb")
        return random.choice(moves)

    def play_round(self, user_input: str):
        if self.state.game_over:
            print("Game already ended.")
            return

        user_move = user_input.strip().lower()

        if not validate_move(user_move, self.state.user_bomb_used):
            print(f"Round {self.state.round_number + 1}: Invalid move. Round wasted.")
            self.state.round_number += 1
            if self.state.round_number >= 3:
                self.state.game_over = True
            return

        bot_move = self.bot_move()
        winner = resolve_round(user_move, bot_move)

        self.state = update_game_state(
            self.state,
            user_move,
            bot_move,
            winner
        )

        print(f"\nRound {self.state.round_number}")
        print(f"User played: {user_move}")
        print(f"Bot played: {bot_move}")

        if winner == "draw":
            print("Result: Draw")
        elif winner == "user":
            print("Result: You win this round!")
        else:
            print("Result: Bot wins this round!")

    def final_result(self):
        print("\n=== Final Result ===")
        print(f"Your Score: {self.state.user_score}")
        print(f"Bot Score: {self.state.bot_score}")

        if self.state.user_score > self.state.bot_score:
            print("🏆 You win the game!")
        elif self.state.bot_score > self.state.user_score:
            print("🤖 Bot wins the game!")
        else:
            print("🤝 The game is a draw!")



def main():
    agent = RPSPlusRefereeAgent()
    agent.explain_rules()

    while not agent.state.game_over:
        user_input = input("Enter your move: ")
        agent.play_round(user_input)

    agent.final_result()


if __name__ == "__main__":
    main()