Overview

This project implements a minimal conversational AI referee for a Rock–Paper–Scissors–Plus game using Google ADK design principles. The agent manages game flow, validates user input, enforces rules, tracks state across turns, and ends the game automatically after three rounds.

State Model

The game state is stored in a structured GameState object containing:
*round_number
*user_score, bot_score
*user_bomb_used, bot_bomb_used
*game_over
State is not stored in the prompt and is updated only via explicit tools.

Agent & Tool Design

The system separates concerns clearly:

Intent Understanding
*Interprets raw user input and normalizes it into a move.
*Game Logic (Tools)
*validate_move: Ensures move validity and bomb usage constraints.
*resolve_round: Determines round winner based on rules.
*update_game_state: Mutates game state deterministically.

Response Generation
*The agent explains rules, announces round results, and presents the final outcome.

Tradeoffs
*Used a CLI conversational loop instead of a UI for simplicity.
*Bot move selection is random to keep logic minimal.
*ADK concepts are modeled cleanly without external dependencies.

Improvements with More Time
*Add deterministic bot strategies (adaptive or adversarial).
*Convert CLI loop to a web/chat interface.
*Add structured JSON outputs for easier integration.
*Add test coverage for game logic tools.

Why This Design
*This solution prioritizes:
*Correctness of logic
*Clear state ownership
*Explicit tool usage
*Simple, explainable agent behavior
It demonstrates how a conversational agent can safely manage multi-turn game state using ADK-style primitives.