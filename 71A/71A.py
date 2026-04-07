# Way to long words

# Get the number of words
number_of_words = int(input())
words = []

# Get the words
for _ in range(number_of_words):

    word = input()
    if len(word) > 10:
        output = f"{word[0]}{len(word)-2}{word[len(word)-1]}"
        print(output)

    else:
        print(word)

