
class Node:
    def __init__(self,value):
        self.value = value
        self.next = None

class LinkedList:

    def __init__(self, value ):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def isEmpty(self):
        # if self.head is None:
        #     return True
        if self.length == 0:
            return True           

    def append(self, value):
        node = Node(value)
        if self.isEmpty():
            self.head = node
            self.tail = node
        else:
            self.tail.next = node
            self.tail = node    
        self.length += 1
        return True
            
    def prepend(self, value):
        node = Node(value)
        if self.isEmpty():
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head = node
        self.length += 1

        return True

    def insert(self, index, value):
        

        if index < 0 or index >= self.length:
            return False

        if self.isEmpty() or index == 0:
            return self.prepend(value)

        if index == self.length:
            return self.append(value)

        node = Node(value)
                  
        target = self.get(index - 1)

        node.next = target.next
        target.next = node

        self.length += 1

        return True

    def pop(self):
        temp = self.head
        pre = self.head

        if self.length == 0:
            return None

        if self.length == 1:
            self.head = None
            self.tail = None
        
        
        while(temp.next):    
            pre = temp
            temp = temp.next

        
        self.tail = pre
        self.tail.next = None

        self.length -= 1
           
        return temp

    def pop_first(self):

        if self.isEmpty():
            return None
        temp = self.head
        self.head = self.head.next
        temp.next = None

        self.length -= 1

        if self.length == 0:
            self.tail = None
 
        return temp

    def get(self, index):

        if index < 0 or index >= self.length:
            return None
            # raise IndexError(f"Index {index} is out of range for list of length {self.length}")
        

        temp = self.head

        for _ in range(index):
            temp = temp.next

        return temp

    def set_value(self, index, value):
        temp = self.get(index)
        if temp:
            temp.value = value
            return True
        return False

    def print_list(self):
        x = self.head
        while(x != None):
            print(f"{[x.value]}", end = " ")
            x = x.next
        print()

    def remove(self, index):
        if index < 0 or index >= self.length:    
            return None
        if index == 0:
            return self.pop_first()
        if index == self.length:
            return self.pop()

        
        prev = self.get(index-1)
        temp= prev.next
        prev.next = temp.next
        temp.next = None

        self.length -= 1

        return temp

    # def reverse(self):
    #     temp = self.head
    #     self.head = self.tail
    #     self.tail = temp

    #     after = temp.next
    #     before = None

    #     for _ in range(self.length - 1):
    #         temp.next = before # set's temp.next to before (example: sets to None)
    #         before = temp 
    #         temp = after
    #         after = after.next

    #     temp.next = before
        
    #     return True

    def reverse(self):
            temp = self.head
            self.head = self.tail
            self.tail = temp
    
            after = temp.next
            before = None
    
            for _ in range(self.length):
                after = temp.next
                temp.next = before # set's temp.next to before (example: sets to None)
                before = temp 
                temp = after
        
            
            return True