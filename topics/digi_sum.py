def digit_sum(n):
    total = 0
    while n > 0:
        total += n % 10
        n //= 10
    return total

def print_pattern(num_rows):
    prev_row = [1]

    for row in range(1, num_rows + 1):
        if row == 1:
            current_row = [1]
        else:
            start = sum(digit_sum(x) for x in prev_row)
            current_row = [start + i for i in range(row)]

        spaces = " " * (num_rows - row) * 3
        print(spaces + "  ".join(map(str, current_row)))
        prev_row = current_row

n = int(input("Enter number of rows: "))
print_pattern(n)