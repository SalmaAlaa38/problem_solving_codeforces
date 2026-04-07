# Getting the input

number_of_tests = int(input())
numbers_pre = []
median = []
number_post = []


for _ in range(number_of_tests):
    integ = int(input())
    flag = True
    for i in range(1, integ * 3 + 1):
    
        if i < integ + 1:
            numbers_pre.append(i)
        
        elif flag == True:
            median.append(i)
            flag = False

        else:
            number_post.append(i)
            flag = True

    # print(numbers_pre, median, number_post)    
    for i in range(integ):
        print(numbers_pre[i]," ", median[i], " ", number_post[i], " ", end="")
    
    numbers_pre = []
    median = []
    number_post = []
    # print(numbers_pre, median, number_post)
    print()