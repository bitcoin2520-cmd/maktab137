def count_differences(str1, str2):

    count = 0
    for ch1, ch2 in zip(str1, str2):
        if ch1 != ch2:
            count += 1
    return count

print(count_differences("aBcD", "ABcd"))
