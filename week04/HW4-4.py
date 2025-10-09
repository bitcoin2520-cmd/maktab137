def nested_sum(a):
    total = 0
    for item in a:
        if isinstance(item, list):
            total += nested_sum(item)  
        else:
            total += item
    return total

print(nested_sum([1,[2,3],[4,[5]]]))