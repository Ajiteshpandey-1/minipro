board={1:0,2:0,3:0,
       4:0,5:0,6:0,
       7:0,8:0,9:0}
wins = [
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [1,4,7],
    [2,5,8],
    [3,6,9],
    [1,5,9],
    [3,5,7]
]

class Player():
    def __init__(self,name,symbol):
        self.name = name
        self.symbol=symbol

    def move(self):
        while True :
            position=int(input("enter your choice from 1 to 9"))

            if 0<position<=9:
                if board[position]==0:
                    board[position]=self.symbol
                    break
                else:
                    print('try another place it is occupied ')
            else:
                print("invalid input try again from 1 to 9")
player1=Player('ajitesh','x')
player2=Player('ajju','o')
current=player1

game_over=False

while True:
    print(board.values())
    current.move()

    for combo in wins:
        if (board[combo[0]] ==
        board[combo[1]] ==
        board[combo[2]] != 0):
           print(current.name, "won!")
           game_over=True
           break
    
    if game_over:
         break

    if all(board[pos] != 0 for pos in board):
           print("Match Draw!")
           break
    if current ==player1:
            current=player2
    else:
            current =player1
        