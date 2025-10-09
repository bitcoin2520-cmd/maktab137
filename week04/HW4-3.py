def most(list):
    count = {}
    for item in list:
        if item in count:
            count[item] += 1
        else:
            count[item] = 1

    return max(count, key=count.get)

print(most([1,2,3,3,3,2]))
