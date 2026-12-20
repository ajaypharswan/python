#treasure map - "where you want put your treasury"
banner = r'''
 _____ ____  _____    _    ____  _   _ ____  _____     __  __    _    ____  
|_   _|  _ \| ____|  / \  / ___|| | | |  _ \| ____|   |  \/  |  / \  |  _ \ 
  | | | |_) |  _|   / _ \ \___ \| | | | |_) |  _|     | |\/| | / _ \ | |_) |
  | | |  _ <| |___ / ___ \ ___) | |_| |  _ <| |___    | |  | |/ ___ \|  __/ 
  |_| |_| \_\_____/_/   \_\____/ \___/|_| \_\_____|   |_|  |_/_/   \_\_|    
'''

print(banner)
print("\n Where you want to put your treasure")
row1 = ["⬜️", "⬜️", "⬜️"]
row2 = ["⬜️", "⬜️", "⬜️"]
row3 = ["⬜️", "⬜️", "⬜️"]
map = [row1, row2, row3]

print(f"{row1}\n{row2}\n{row3}")
position = input("Enter column and row : ")

col = int(position[0]) - 1
row = int(position[1]) - 1
map[row][col] = "X"
print("\n")
print("\n")
print(f"{row1}\n{row2}\n{row3}")