def match(taste, movie):
    result=0
    for i in range(len(taste)):
        result+=(taste[i]*movie[i])
        i+=1
    return result
