
# 1. Square Pattern
print("1. Square Pattern")
rows = 5

for i in range(rows):
    print("* " * rows)

print()


# 2. Right Triangle
print("2. Right Triangle")

for i in range(1, 6):
    print("* " * i)

print()


# 3. Inverted Right Triangle
print("3. Inverted Right Triangle")

for i in range(5, 0, -1):
    print("* " * i)

print()


# 4. Left Triangle
print("4. Left Triangle")

rows = 5

for i in range(1, rows + 1):
    print("  " * (rows - i) + "* " * i)

print()


# 5. Inverted Left Triangle
print("5. Inverted Left Triangle")

for i in range(rows, 0, -1):
    print("  " * (rows - i) + "* " * i)

print()


# 6. Pyramid
print("6. Pyramid")

rows = 5

for i in range(rows):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))

print()


# 7. Inverted Pyramid
print("7. Inverted Pyramid")

for i in range(rows, 0, -1):
    print(" " * (rows - i) + "* " * (2 * i - 1))

print()


# 8. Diamond
print("8. Diamond")

for i in range(rows):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))

for i in range(rows - 2, -1, -1):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))

print()


# 9. Hollow Square
print("9. Hollow Square")

rows = 5

for i in range(rows):
    for j in range(rows):
        if i == 0 or i == rows - 1 or j == 0 or j == rows - 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()

print()


# 10. Hollow Pyramid
print("10. Hollow Pyramid")

rows = 5

for i in range(rows):
    for j in range(2 * rows - 1):
        if j == rows - i - 1 or j == rows + i - 1 or i == rows - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

print()


# 11. Hourglass Pattern
print("11. Hourglass")

rows = 5

for i in range(rows, 0, -1):
    print(" " * (rows - i) + "* " * i)

for i in range(2, rows + 1):
    print(" " * (rows - i) + "* " * i)

print()


# 12. Butterfly Pattern
print("12. Butterfly")

rows = 5

for i in range(1, rows + 1):
    print("* " * i + "  " * (2 * (rows - i)) + "* " * i)

for i in range(rows - 1, 0, -1):
    print("* " * i + "  " * (2 * (rows - i)) + "* " * i)

print()


# 13. Sandglass Pattern
print("13. Sandglass")

rows = 5

for i in range(rows):
    print(" " * i + "* " * (rows - i))

for i in range(1, rows):
    print(" " * (rows - i - 1) + "* " * (i + 1))





# Triangle Pattern Programs
rows = 5

# 1. Increasing Triangle
print("1. Increasing Triangle")

for i in range(1, rows + 1):
    print("* " * i)

print()


# 2. Decreasing Triangle
print("2. Decreasing Triangle")

for i in range(rows, 0, -1):
    print("* " * i)

print()


# 3. Right Aligned Triangle
print("3. Right Aligned Triangle")

for i in range(1, rows + 1):
    print("  " * (rows - i) + "* " * i)

print()


# 4. Inverted Right Aligned Triangle
print("4. Inverted Right Aligned Triangle")

for i in range(rows, 0, -1):
    print("  " * (rows - i) + "* " * i)

print()


# 5. Full Pyramid
print("5. Full Pyramid")

for i in range(rows):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))

print()


# 6. Inverted Pyramid
print("6. Inverted Pyramid")

for i in range(rows, 0, -1):
    print(" " * (rows - i) + "* " * (2 * i - 1))

print()


# 7. Hollow Pyramid
print("7. Hollow Pyramid")

for i in range(rows):
    for j in range(2 * rows - 1):
        if j == rows - i - 1 or j == rows + i - 1 or i == rows - 1:
            print("*", end="")
        else:
            print(" ", end="")
    print()

print()


# 8. Diamond Triangle
print("8. Diamond Triangle")

for i in range(rows):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))

for i in range(rows - 2, -1, -1):
    print(" " * (rows - i - 1) + "* " * (2 * i + 1))
