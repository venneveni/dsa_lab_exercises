num = list(map(int, input("Enter numbers: ").split()))
counter = 0
for i in range(len(num)):
    for j in range(i + 1, len(num)):
        if num[i] == num[j]:
            counter += 1
print(counter)