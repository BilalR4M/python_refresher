guests = ['Sampath', 'Thusa', 'Jason', 'Pathum', 'Ashika']

for guest in guests:
    print(f"Dear {guest}, you are invited to my dinner party.")

print(f"\nUnfortunately, {guests.pop(2)} can't make it to the dinner party.")

guests.insert(2, 'Arshad')
print(f"\nDear {guests[2]}, you are invited to my dinner party.")

print("\n\t!!!I have found a bigger dinner table guys!!!")

print("\nDear John, you are invited to my dinner party.")
guests.insert(0, 'John')

print("Dear Sam, you are invited to my dinner party.")
middle = int(len(guests)/2 + 1) 
guests.insert(middle, 'Sam')

print("Dear Mike, you are invited to my dinner party.")
guests.append('Mike')

print("\n\nHere is the updated guest list invitations:\n")

for guest in guests:
    print(f"Dear {guest}, you are invited to my dinner party.")


print("\n\nUnfortunately, I can only invite two people to the dinner party.")

while len(guests) > 2:
    removed_guest = guests.pop()
    print(f"Dear {removed_guest}, I am sorry to inform you that you are no longer invited to the dinner party.")

for guest in guests:
    print(f"Dear {guest}, you are still invited to my dinner party.")

del guests[0]
del guests[0]

print("\nThe guest list is now empty:", guests)
