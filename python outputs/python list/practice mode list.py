numbers = list(map(int, input("Numbers: ").split()))
distinct_odd = []
distinct_even = []   

for n in numbers:
    if  n % 2 == 0 and n not in distinct_even:
        distinct_even.append(n)
    elif n % 2 != 0 and n not in distinct_odd:
        distinct_odd.append(n)

distinct_even.sort()
distinct_odd.sort()

print("Distinct even numbers:", distinct_even)
print("Distinct odd numbers:", distinct_odd)
