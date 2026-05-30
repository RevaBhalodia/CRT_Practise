string = input("Enter String: ")

result = [''] * len(string)

for i in range(len(string)):
    if string[i] == ' ':
        result[i] = ' '

j = len(string) - 1

for i in range(len(string)):

    if string[i] != ' ':

        while result[j] == ' ':
            j -= 1

        result[j] = string[i]
        j -= 1

print("".join(result))