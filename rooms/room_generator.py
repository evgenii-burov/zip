with open("rooms/room.txt", 'w') as file:
    for y in range(9):
        for x in range(16):
            file.write('.')
        file.write('\n')