from game import Game
from agents.randomAgent import RandomAgent
from agents.minimaxAgent import MinimaxAgent
from agents.qLearningAgent import QLearningAgent

def playNewGame(game: Game, agent: RandomAgent | MinimaxAgent):
  game.reset()
  while True:
    game.printGrid()
    game.makeHumanMove('X')
    if game.checkFinish():
      break
    move = agent.chooseMove(game, 'O')
    game.makeMove(move, 'O')
    if game.checkFinish():
      break

if __name__ == "__main__":
  game = Game()
  choice = input("Choose your opponent\n(1) Random Agent\n(2) Minimax Agent\n(3) QLearning Agent\n>")
  if choice == '1':
    agent = RandomAgent()
  elif choice == '2':
    agent = MinimaxAgent()
  elif choice == '3':
    agent = QLearningAgent(epsilon=0.0)
    agent.load()
  else :
    print("invalid choice")
    agent = None

  if agent:
    playNewGame(game, agent)
  
  