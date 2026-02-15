num = list(map(int, input("Enter numbers: ").split()))

for i in range(0, len(num)):

    if num[i] % 2 == 0:
        print(num[i], end=' ')
    

