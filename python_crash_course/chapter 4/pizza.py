pizzas = ['Margherita','Pepperoni', 'Meat Lovers']

for pizza in pizzas:
    print(f"I like {pizza} pizza!")

friend_pizzas = pizzas[:]

pizzas.append("Hawaiian")
friend_pizzas.append("Veggie Delight")

print("My favorite pizzas are:")
for pizza in pizzas:
    print(f"- {pizza}")

print("\nMy friend's favorite pizzas are:")
for pizza in friend_pizzas:
    print(f"- {pizza}")

print("\nI really love pizza!")