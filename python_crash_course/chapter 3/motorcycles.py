motorcycles = []

motorcycles.append('honda')
motorcycles.append('yamaha')
motorcycles.append('suzuki')

print(motorcycles)

motorcycles.insert(0, 'ducati')

print(motorcycles)

# del motorcycles[0]

# print(motorcycles)

# popped_motorcycle = motorcycles.pop()
# print(popped_motorcycle)

# print(motorcycles)

popped_motorcycle = motorcycles.pop(2)
print(popped_motorcycle)

print(motorcycles)
motorcycles.remove('ducati')
print(motorcycles)