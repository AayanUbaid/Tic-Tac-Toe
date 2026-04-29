board = ['', '', '','' ,'' ,'' ,'' ,'' ,'']


def game(board):
    print(f'{board[0]}  |   {board[1]} |    {board[2]}')
    print(f'{board[3]}  |   {board[4]} |    {board[5]}')
    print(f'{board[6]}  |   {board[7]} |    {board[8]}')

# game(board)


def logic(board):
    if board[0] == '✅' and board[1] == '✅' and board[2] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[0] == '✅' and board[3] == '✅' and board[6] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[3] == '✅' and board[4] == '✅' and board[5] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[6] == '✅' and board[7] == '✅' and board[8] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[1] == '✅' and board[4] == '✅' and board[7] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[2] == '✅' and board[5] == '✅' and board[8] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[0] == '✅' and board[4] == '✅' and board[8] == '✅':
        print('Congrats, Player 1 Wins')
        return True
    elif board[2] == '✅' and board[4] == '✅' and board[6] == '✅':
        print('Congrats, Player 1 Wins')
        return True        
    
    elif board[0] == '❎' and board[1] == '❎' and board[2] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[0] == '❎' and board[3] == '❎' and board[6] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[3] == '❎' and board[4] == '❎' and board[5] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[6] == '❎' and board[7] == '❎' and board[8] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[1] == '❎' and board[4] == '❎' and board[7] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[2] == '❎' and board[5] == '❎' and board[8] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[0] == '❎' and board[4] == '❎' and board[8] == '❎':
        print('Congrats, Player 2 Wins')
        return True
    elif board[2] == '❎' and board[4] == '❎' and board[6] == '❎':
        print('Congrats, Player 2 Wins')
        return True
        

def inputs(board):
    for i in range(len(board)):
        game(board)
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

