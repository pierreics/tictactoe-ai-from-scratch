import random
import json
from game import Game
from agents.randomAgent import RandomAgent

class QLearningAgent:
  def __init__(self, alpha = 0.2, gamma = 0.95, epsilon = 0.99):
    self.qtable = {}
    self.alpha = alpha
    self.gamma = gamma
    self.epsilon = epsilon

  def getState(self, game: Game):
    return "".join(cell if cell else '.' for line in game.grid for cell in line)

  def chooseMove(self, game: Game, player: str):
    state = self.getState(game)
    validMoves = game.getFreeMoves()
    if random.random() < self.epsilon:
      return random.choice(validMoves)
    else: 
      if state not in self.qtable:
        return random.choice(validMoves)
      else:
        maxVal = float("-inf")
        bestMove = None
        for move in validMoves:
          val = self.qtable[state].get(move, 0.0)
          if val > maxVal:
            maxVal = val
            bestMove = move
        return bestMove

  def learn(self, state, action , reward, nextState, done):
    if state not in self.qtable:
      self.qtable[state] = {}
    if action not in self.qtable[state]:
      self.qtable[state][action] = 0.0
    oldQ = self.qtable[state][action]
    if done or nextState not in self.qtable or not self.qtable[nextState]:
      newBestQ = 0.0
    else :
      newBestQ = max(self.qtable[nextState].values())
    newQ = oldQ + self.alpha * (reward + self.gamma * newBestQ - oldQ)
    self.qtable[state][action] = newQ


  def train(self, game: Game, opponent: RandomAgent, episodes= 50000):
    for _ in range(episodes):
      game.reset()
      done = False
      while not done:
        reward = 0.0
        state = self.getState(game)
        action = self.chooseMove(game)
        game.makeMove(action, 'O')
        if game.checkDraw():
          done = True
        elif game.checkWin():
          reward = 1.0
          done = True
        newState = self.getState(game)
        if done:
          self.learn(state, action, reward, newState, done)
          break
        game.makeMove(opponent.chooseMove(game, 'X'), 'X')
        if game.checkDraw():
          done = True
        elif game.checkWin():
          reward = -1.0
          done = True
        newState = self.getState(game)
        self.learn(state, action, reward, newState, done)
      self.epsilon = max(0.05, self.epsilon * 0.9995)
    self.save()
        
  def save(self, filename="qtable.json"):
    with open(filename, "w") as f:
      json.dump(self.qtable, f, indent=2)

  def load(self, filename="qtable.json"):
    with open(filename, "r") as f:
      self.qtable = json.load(f)


