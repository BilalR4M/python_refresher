sandwich_orders = ['double_cheese', 'hamburger', 'egg', 'egg', 'smashed burger', 'vegie', 'egg', 'grilled cheese', 'zinger']

finished_orders = []

while sandwich_orders:
    current_order = sandwich_orders.pop()

    if current_order == 'egg':
        continue

    print(f"I made your {current_order} sandwich.")

    finished_orders.append(current_order)

print("\n---Completed orders---")
for sandwich in finished_orders:
    print(sandwich)