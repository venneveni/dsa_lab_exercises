num = list(map(int, input("Enter numbers: ").split()))

for i in range(1, len(num)):
    if num[i - 1] * num[i] > 0:
        print(num[i - 1], num[i])
        break