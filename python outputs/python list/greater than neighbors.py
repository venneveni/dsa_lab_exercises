num = list(map(int, input("Enter numbers: ").split()))
count = 0
for i in range(1, len(num) - 1):
    if num[i -1] < num[i] > num[i + 1]:
        count += 1

        
print(count)