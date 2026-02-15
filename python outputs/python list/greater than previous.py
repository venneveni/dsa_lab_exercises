num = list(map(int, input("Enter numbers: ").split()))

for i in range(0, len(num) -1):
    if num[i] < num[i + 1]:
        print(num[i + 1], end=' ') 