from agents.qLearningAgent import QLearningAgent
from agents.randomAgent import RandomAgent
from game import Game

if __name__ == "__main__":
  game = Game()
  opponent = RandomAgent()
  agent = QLearningAgent()
  print("Training starts now!")
  agent.train(game, opponent)
  print(f"Training ended, learned {len(agent.qtable)} states")