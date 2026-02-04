def evaluate_expression(operation, *args):
    if(operation == 'add'):
        sum = 0 
        for i in args:
            sum += i
        return sum
    elif(operation == 'mul'):
        a = 1
        for i in args:
            a *= i
        return a
    elif(operation == 'sub'):
        a = args[0]
        for i in range(1,len(args)):
            a -= args[i]
        return a
    elif(operation == 'div'):
        a = args[0]
        for i in range(1,len(args)):
            if(args[i] == 0):
                raise ValueError 
            a /= args[i]
        return a
    else:
        raise ValueError 