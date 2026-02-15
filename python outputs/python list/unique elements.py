num = list(map(int, input("Enter numbers: ").split()))
for i in range(len(num)):
    for j in range(len(num)):
        if i != j and num[i] == num[j]:
            break
    else:
        print(num[i], end=' ')