# Get the numbers

number_of_cases = int(input())
numbers = []
for _ in range(number_of_cases):
    string = input()
    string2 = string.split(" ")
    for i in range(7):
        numbers.append(-(int(string2[i])))

    print(sum(numbers) + (-min(numbers) * 2))
    numbers = []
    string, string2 = "", ""