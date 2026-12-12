def display_board(game):
  print("===================")
  for i in range(3):
    for j in range(3):
      if game[i][j]=='':
        print('_',end=' , ')
      else:
        print(game[i][j],end=' , ')
    print()
  print("====================")
  
def check_win(game):
  for i in range(3):
    if game[i][0] == game[i][1] and game[i][0]==game[i][2] and game[i][0]!='':
      return True
    if game[0][i] == game[1][i] and game[0][i]==game[2][i] and game[0][i]!='':
      return True

  if game[0][0] == game[1][1] == game[2][2] and game[0][0]!='':
    return True

  if game[0][2] == game[1][1] == game[2][0] and game[0][2]!='':
    return True
  return False

def complete(game):
  count = 0
  for x in game:
    count += x.count('')
  if count==0:
    return True, count
  return False, count 


game = [['','',''],['','',''],['','','']]
turn = {1:'O',2:'X'}
choice = 'n'

player=1
start = True
while not complete(game)[0]:
  try:
    if not start:
      choice = input("Do you want to play further (y/n)?")
      if choice.lower()=='n':
        break
    print()
    print(f"Turn for Player {player} - {turn[player]}")
    print()
    start = False
    row = int(input("enter row number (0,1,2) -"))
    col = int(input("enter col number (0,1,2) -"))
  except:
    print("Input valid position")
    continue
  else:
    if row in range(3) and col in range(3):
      if game[row][col] == '':
        game[row][col] = turn[player]
        display_board(game)
        if check_win(game):
          print(f"Player {player} won!!")
          break
        player = 2 if player==1 else 1
      else:
        print("The position is filled already. Input again")
        continue
    else:
      print("Input should be 0,1 and 2 only")
      continue
else:
  print("!!!!Draw!!!!")