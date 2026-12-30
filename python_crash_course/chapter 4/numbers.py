values = [value for value in range (1, 101)]
print(min(values))
print(max(values))
print(sum(values))

odd_numbers = list(range(1, 21, 2))
for number in odd_numbers:
    print(number)


multiples_of_three = list(range(3, 31, 3))
for multiple in multiples_of_three:
    print(multiple)

cubes = [value**3 for value in range(1,11)]
for cube in cubes:
    print(cube)


