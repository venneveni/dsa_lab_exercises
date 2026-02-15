num = list(map(int, input("Enter numbers: ").split()))

for i in range(0, len(num), 2):
    if num[i]:
        print(num[i], end=' ')

