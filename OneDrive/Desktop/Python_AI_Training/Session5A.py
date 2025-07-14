#Chess board with nested loop 

white_square = '\u25A0'
black_square = '\u25A1'

#"""
for rows in range(0,8):
    for columns in range(0,8):
        if rows % 2 == 0:
            if columns % 2 == 0:
                print(white_square,end=' ')
            else:
                print(black_square,end=' ')
        else:
            if columns % 2 == 0:
                print(black_square,end=' ')   
            else:
                print(white_square,end=' ')       
    print( )

"""
for rows in range(0,8):
    for columns in range(0,8):
        if (rows+columns) % 2 == 0:
            print(white_square,end=' ')
        else:
            print(black_square,end=' ')
    print( )
"""