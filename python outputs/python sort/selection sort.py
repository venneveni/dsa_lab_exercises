num_list = list(map(int, input("Numbers: ").split()))

n = len(num_list)

for i in range(n - 1):
    print(i + 1)
    min_index = i

    # find the index of the minimum
    for j in range(i + 1, n):
        if num_list[j] < num_list[min_index]:
            min_index = j

    # move the min element to index i
    min_value = num_list.pop(min_index)
    num_list.insert(i, min_value)

    print(num_list)

print(num_list)
