import random
from game import Game


class RandomAgent:

  def chooseMove(self, game: Game, player : str) -> int:
    free = game.getFreeMoves()
    move = random.choice(free)
    return move




    
  
