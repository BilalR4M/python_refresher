
def show_messages(messages):
    messages.reverse()
    while messages:
        current = messages.pop()
        sent_messages.append(current) 

messages = ['crouch', 'prawn', 'left', 'right', 'up', 'down']
sent_messages = []

show_messages(messages[:])
print(messages)
print(sent_messages)