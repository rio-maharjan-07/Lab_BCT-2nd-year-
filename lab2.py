
def DDA(x1, y1, x2, y2):

    dx = x2 - x1
    dy = y2 - y1

    steps = max(abs(dx), abs(dy))

    x_inc = dx / steps
    y_inc = dy / steps

    x = x1
    y = y1

    print("X\tY")
    
    for i in range(steps + 1):
        print(round(x), "\t", round(y))

        x = x + x_inc
        y = y + y_inc


# Main program
print("DDA Line Drawing Algorithm")

x1 = int(input("Enter x1: "))
y1 = int(input("Enter y1: "))
x2 = int(input("Enter x2: "))
y2 = int(input("Enter y2: "))

DDA(x1, y1, x2, y2)


for question 1
Enter x1: 1
Enter y1: 2
Enter x2: 9
Enter y2: 5

for question 2
Enter x1: 2
Enter y1: 1
Enter x2: 5
Enter y2: 9

for question 3
Enter x1: 1
Enter y1: 6
Enter x2: 9
Enter y2: 2

for question 4
Enter x1: 2
Enter y1: 4
Enter x2: 9
Enter y2: 4
