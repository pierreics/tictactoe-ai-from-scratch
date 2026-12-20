class Game:

  def __init__(self):
      self.reset()

  def reset(self):
      self.grid = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]]
  
  #Print current grid
  def printGrid(self):
      print("\n")
      print("   " + self.grid[0][0] + " | " + self.grid[0][1] + " | " + self.grid[0][2])
      print("  " + "---+---+---")
      print("   " + self.grid[1][0] + " | " + self.grid[1][1] + " | " + self.grid[1][2])
      print("  " + "---+---+---")
      print("   " + self.grid[2][0] + " | " + self.grid[2][1] + " | " + self.grid[2][2])
      print("\n")
  
  #Check if there's a draw
  def checkDraw(self) -> bool:
    return not self.getFreeMoves() and not self.checkWin()

  #Takes the move and the player and makes the move, it does no checks on the move
  def makeMove(self, move: int, player: str):
      self.grid[move // 3][move % 3] = player
  
  #Takes the numer of the cell and makes it free again
  def cancelMove(self, move: int):
      self.grid[move // 3][move % 3] = str(move+1)

  #Checks the grind and return a list with free moves
  def getFreeMoves(self)->list[int]:
    return [i for i in range(9) if self.grid[i // 3][i % 3] not in ('X', 'O')]
  
  # It asks to the human player for the move, checks if it's valid (valid cell and free cell) and make the move
  def makeHumanMove(self, player: str):
      while True:
          try:
              move = int(input("> Insert a Move ")) - 1
          except ValueError:
              print("> Invalid Move")
              continue
          if move < 0 or move > 8 or self.grid[move // 3][move % 3] in ("X", "O"):
              print("> Invalid Move")
              continue
          self.makeMove(move, player)
          break
  #It returns True if the game is finished (draw, win or loss) and print the result, or  False if it is not 
  def checkFinish(self):
      winner = self.checkWin()
      if winner:
          self.printGrid()
          print(f"{winner} won\n")
          return True
      draw = self.checkDraw()
      if draw:
          self.printGrid()
          print("Draw\n")
          return True
      return False
  
  ## If someone won it returns the player ,else it returns None
  def checkWin(self):
      WINLINES = [
          ((0, 0), (0, 1), (0, 2)),
          ((1, 0), (1, 1), (1, 2)),
          ((2, 0), (2, 1), (2, 2)),
          ((0, 0), (1, 0), (2, 0)),
          ((0, 1), (1, 1), (2, 1)),
          ((0, 2), (1, 2), (2, 2)),
          ((0, 0), (1, 1), (2, 2)),
          ((2, 0), (1, 1), (0, 2)),
      ]
  
      for (r1, c1), (r2, c2), (r3, c3) in WINLINES:
          a = self.grid[r1][c1]
          b = self.grid[r2][c2]
          c = self.grid[r3][c3]
          if a in ("X", "O") and a == b == c:
              return a
      return None
