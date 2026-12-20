from game import Game
  
  
class MinimaxAgent:
  
    # Make the best move possible by using the minimaxxing alghoritm
    def chooseMove(self, game: Game, player: str):
        bestScore = float("-inf")
        bestMove = -1
        for i in game.getFreeMoves():
            game.makeMove(i , player)
            score = self.minimax(game, 0, "X", float("-inf"), float("inf"))
            game.cancelMove(i)
            if score > bestScore:
                bestScore = score
                bestMove = i
        return bestMove
    
    #Minimaxxing alghoritm
    def minimax(self, game: Game, depth: int, player: str, alpha: float, beta: float) -> int:
        winner = game.checkWin()
        if winner  == "O":
            return 10 - depth
        elif winner == "X":
            return -10 + depth
        elif game.checkDraw():
            return 0
    
        if player == "O":
            bestScore = float("-inf")
            for i in game.getFreeMoves():
                game.makeMove(i, "O")
                score = self.minimax(game,  depth + 1, "X", alpha, beta)
                game.cancelMove(i)
                bestScore = max(score, bestScore)
                alpha = max(alpha, bestScore)
                if alpha >= beta:
                  return bestScore
            return bestScore
    
        elif player == "X":
            bestScore = float("inf")
            for i in game.getFreeMoves():
                game.makeMove(i, "X")
                score = self.minimax(game,  depth + 1, "O", alpha, beta)
                game.cancelMove(i)
                bestScore = min(score, bestScore)
                beta = min(beta, bestScore)
                if alpha >= beta:
                  return bestScore
            return bestScore
  
  

  
  
