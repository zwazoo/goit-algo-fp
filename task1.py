"""Singly linked list implementation with reverse, merge sort, and merge operations."""

class Node:
    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self, data=None):
        self.head = None
        if data:
            for item in data:
                self.insert_at_end(item)

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def insert_after(self, prev_node: Node, data):
        if prev_node is None:
            print("Previous node does not exist.")
            return
        
        new_node = Node(data)
        new_node.next = prev_node.next
        prev_node.next = new_node

    def delete_node(self, key: int):
        cur = self.head
        if cur and cur.data == key:
            self.head = cur.next
            cur = None
            return
        prev = None
        while cur and cur.data != key:
            prev = cur
            cur = cur.next
        if cur is None:
            return
        prev.next = cur.next
        cur = None

    def search_element(self, data: int) -> Node | None:
        cur = self.head
        while cur:
            if cur.data == data:
                return cur
            cur = cur.next
        return None

    def print_list(self):
        list_elements = []
        current = self.head
        while current:
            list_elements.append(current.data)
            current = current.next
        print(list_elements)

    def reverse(self):
        prev = None
        current = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

    def merge_sort(self, head):
        if head is None or head.next is None:
            return head

        middle = self.get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left_half = self.merge_sort(head)
        right_half = self.merge_sort(next_to_middle)

        sorted_list = self.sorted_merge(left_half, right_half)
        return sorted_list
    
    def get_middle(self, head):
        if head is None:
            return head
        
        slow = head
        fast = head

        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        
        return slow
    
    def sorted_merge(self, a, b):
        if a is None:
            return b
        if b is None:
            return a
        
        if a.data <= b.data:
            result = a
            result.next = self.sorted_merge(a.next, b)
        else:
            result = b
            result.next = self.sorted_merge(a, b.next)
        
        return result
    
    def merge_sorted_lists(self, list1, list2):
        merged_list = LinkedList()
        merged_list.head = self.sorted_merge(list1.head, list2.head)
        return merged_list

if __name__ == "__main__":
    llist = LinkedList([38, 27, 43, 3, 9, 82, 10])

    print("\nOriginal list:")
    llist.print_list()

    llist.reverse()
    print("\nReversed list:")
    llist.print_list()

    llist.head = llist.merge_sort(llist.head)
    print("\nSorted list:")
    llist.print_list()

    llist2 = LinkedList([25, 5, 15, 35, 45])
    llist2.head = llist2.merge_sort(llist2.head)
    merged_list = LinkedList().merge_sorted_lists(llist, llist2)
    print("\nMerged sorted list:")
    merged_list.print_list()
