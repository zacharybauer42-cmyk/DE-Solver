# This is the derivative funciton, change the return statement to reflect your given equation
def slope(x, y): 
    return 2*x + y

def EulerSolve(y0, x0, h, f, x_n):
    # determine the number of steps of size h away from x_n starting at x0
    StepsAway = round((x_n - x0) / h)

    # initialize the x and y value lists
    XVals = [x0]
    YVals = [y0]
    # create the variables for the previous x, y and next x, y
    PrevY = y0
    PrevX = x0
    NextY = 0
    NextX = 0

    # loop over the range x_n - x0 by steps of size h specified by user
    for steps in range(StepsAway): 

        # use the numerical solving equation to find NextY and then increment x by h
        NextY = PrevY + h * f(PrevX, PrevY)
        NextX = PrevX + h

        # append the xvals and yvals lists with the new x, y
        XVals.append(NextX)
        YVals.append(NextY)

        # reassign x, y for the next iteration
        PrevX = NextX
        PrevY = NextY

    # print out the contents of the x values and y values in a nice clean list
    Pairs = zip(XVals, YVals)

    print(f"{'X Value':>3} {'Y Value':>8}")
    print("----------------")
    
    for x, y in Pairs: 
        print(f"{x:>3.3f} {y:>8.3f}")

EulerSolve(y0 = 2, x0 = 1, h = 0.5, f = slope, x_n = 2)

