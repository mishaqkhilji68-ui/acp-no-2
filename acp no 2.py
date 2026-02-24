def square(start,end):
    square=[]
    for n in range(start, end+1):
        square.append(n*n)
    print("SQUARES", square)
    print("EVEN SQUARES", square)
    for sq in square:
         print(sq, end="")
    print("\nOddSquares:", end)
    for sq in square:
        if sq% 2 != 0:
            square(1,10)
          