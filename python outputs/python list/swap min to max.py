num = list(map(int, input("Enter numbers: ").split()))

min_index = num.index(min(num))
max_index = num.index(max(num))
num[min_index], num[max_index] = num[max_index], num[min_index]
print(end=" ".join(map(str, num)))
