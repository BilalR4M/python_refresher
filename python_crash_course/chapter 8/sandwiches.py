def sandwich_order(*sandwiches):
    print("Sandwiches you ordered.")
    for sandwich in sandwiches:
        print(f"- {sandwich}")

sandwich_order('Burger')
sandwich_order('Cheese burger', 'Club sandwich')
sandwich_order('Chicken burger', 'Tuna sandwich', 'Egg sandwich')