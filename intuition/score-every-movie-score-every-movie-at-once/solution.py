def scores(movies, taste):
    result =[]
    for i in range(len(movies)):
        total=0
        for j in range(len(movies[i])):
            total += movies[i][j]*taste[j]
        result.append(total)
    return result
    