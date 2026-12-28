class SinglyLinkedListNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    
    def __init__(self):
        self.head = None
    
    def get(self, index: int) -> int:
        if index < 0:
            return -1

        ptr = self.head
        
        for _ in range(index):
            if ptr is None:
                return -1
            ptr = ptr.next
        
        if ptr is None:
            return -1
        
        return ptr.data
        

    def insertHead(self, val: int) -> None:
        newNode = SinglyLinkedListNode(val)

        newNode.next = self.head
        self.head = newNode

        

    def insertTail(self, val: int) -> None:
        newNode = SinglyLinkedListNode(val)

        ptr = self.head
        if ptr is None: 
            self.head = newNode
            return

        while (ptr.next is not None):
            ptr = ptr.next

        ptr.next = newNode

    def remove(self, index: int) -> bool:
        
        if index <0 or self.head is None:
            return False
        

        if index == 0:
            self.head = self.head.next
            return True
        
        ptr = self.head
        for _ in range(index - 1):
            ptr = ptr.next
            if ptr is None:
                return False
        
        if ptr.next is None:
            return False
                    
        
        ptr.next = ptr.next.next
        return True
        

    def getValues(self) -> List[int]:

        values = []

        ptr = self.head

        while(ptr is not None):
            values.append(ptr.data)
            ptr = ptr.next
        
        return values
        
