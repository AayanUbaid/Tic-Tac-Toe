board = ['', '', '','' ,'' ,'' ,'' ,'' ,'']


def game(board):
    print(f'{board[0]}  |   {board[1]} |    {board[2]}')
    print(f'{board[3]}  |   {board[4]} |    {board[5]}')
    print(f'{board[6]}  |   {board[7]} |    {board[8]}')

# game(board)



def logic(board):
    winning_combinations = [[0,1,2],[0,3,6],[3,4,5],[6,7,8],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for win in winning_combinations:    
        if all(board[i] == '✅' for i in win):
            print('Congrats, Player 1 Wins')
            return True
        elif all(board[i] == '❎'for i in win):
            print('Congrats, Player 2 Wins')
            return True
        

def inputs(board):
    for i in range(len(board)):
        game(board)        
        print("0 | 1 | 2")
        print("3 | 4 | 5")
        print("6 | 7 | 8")

        if i%2 == 0:
            position = int(input("Player 1, Enter the position you have to mark: "))
            board[position] = '✅'
            if logic(board) == True:
                break
        else:
            position = int(input("Player 2, Enter the position you have to mark: "))
            board[position] = '❎'
            if logic(board) == True:
                break
    else:
        print('Its a Draw')

inputs(board)

