class stockArrayADT:
    def __init__(self,capacity):
        self.capacity=capacity
        self.data=[None]*capacity
        self.size=0
        self.is_sorted=True

    def insert(self,stock_item):
        if self.size>=self.capacity:
            print("Stock board is full!")
            return False
        
        if self.size>0 and self.data[self.size-1][0].upper()>stock_item[0].upper():
            self.is_sorted=False

        self.data[self.size]=stock_item
        self.size +=1
        return True  

    def linear_search(self,symbol):
        for i in range(self.size):
            if self.data[i][0].upper()==symbol.upper():
                return i,self.data[i]
        return -1, None  

    def binary_seach(self,symbol):
        low=0
        high=self.size-1
        symbol=symbol.upper()
        while low <= high:
            mid=(low+high)//2
            mid_sym=self.data[mid][0].upper()
            if mid_sym == symbol:
                return mid, self.data[mid]
            elif mid_sym < symbol:
                low = mid+1
            else:
                high=mid-1
        return -1, None

    def smart_search(self,symbol):
        if self.is_sorted:
            print(" [Auto-Selected] Watchlist is sorted -> Using Binary Search O(log n)")
            return self.binary_seach(symbol)
        else:
            print(" [Auto-Selected] Watchlist is unsorted -> Using Linear search O(n)")
            return self.linear_search(symbol)

    def display(self):
        for i in range(self.size):
            print(f" {i+1}. {self.data[i][0]} : ₹{self.data[i][1]}") 



#Creates a utility class for sorting customer accounts.
class PortfolioSorter:
    @staticmethod
    def bubble_sort_by_balance(accounts_list):
        n=len(accounts_list)
        comparisons=0
        arr=accounts_list[:]
        for i in range(n):
            for j in range(0,n-i-1):
                camparisons +=1
                if arr[j].get_balance() > arr[j+1].get_balance:
                    arr[j],arr[j+1]=arr[j+1],arr[j]
        return arr, camparisons


class ActionStack:
    def __init__(self,capacity=50):
        self.capacity=capacity
        self.stack=[None]*capacity
        self.top=-1

    def is_empty(self):
        return self.top==-1

    def push(self,item):
        if self.top>=self.capacity-1:
            print("Stack Overflow!")
            return False
        self.top +=1
        self.stack[self.top]=item
        return True

    def pop(self):
        if self.is_empty():
            return None
        item= self.stack[self.top]
        self.stack[self.top]=None
        self.top -=1
        return item

    @staticmethod
    def check_formula_brackets(expression):
        temp_stack=ActionStack(expression+1)
        pairs={')':'(',']':'[','}':'{'}
        for ch in expression:
            if ch in "([{":
                temp_stack.push(ch)
            elif ch in ")]}":
                if temp_stack.is_empty() or temp_stack.pop() != pairs[ch]:
                    return False
        return temp_stack.is_empty()


#Linear and Circular Queues) using fixed-capacity Python lists,
#handling one-time UPI transfers in arrival order and rotating recurring monthly bills.

class PaymentLinearQueue:        #When multiple users send money at the same time,
#this First-In, First-Out (FIFO) line ensures the first payment requested is the first payment cleared

    def __init__(self,capacity=50):
        self.capacity=capacity
        self.queue=[None]*capacity
        self.front=0
        self.rear=-1
        self.count=0      #Tracks how many payments are currently waiting.

    def enqueue(self,transaction):
        if self.count == self.capacity:
            print("Payment Queue is full!")
            return False
        self.rear += 1
        self.queue[self.rear]= transaction
        self.count +=1
        return True

    def dequeue(self):
        if self.count==0:
            return None
        tx = self.queue[self.front]
        self.queue[self.front]= None
        self.front +=1
        self.count -=1
        return  tx

#Circular Queue for rotating recurring monthly bill payments.
class AutoPayCircularQueue:
    def __init__(self,capacity=5):
        self.capacity=capacity
        self.queue=[None]*capacity
        self.front=0
        self.rear=-1
        self.count=0

    def enqueue(self,due_day,bill_name,amount):
        if self.count == self.capacity:
            print("Auto-Pay Schedule Full!")
            return False
        self.rear=(self.rear + 1) % self.capacity
        self.queue[self.rear] = (due_day,bill_name,amount)
        self.count += 1
        return True

    def _rotate_one(self):
        item=self.queue[self.front]
        self.front=(self.front + 1) % self.capacity
        self.rear=(self.rear + 1) % self.capacity
        self.queue[self.rear]=item
        return item


    def process_by_date(self,today_day):
        if self.count == 0:
            return []
        paid_bills=[]
        for _ in range(self.count):
            due_day,bill_name,amount=self._rotate_one
            if due_day == today_day:
                paid_bills.append(bill_name,amount)
        return paid_bills

    def pay_all_now(self):
        if self.count == 0:
            return []
        paid_bills = []
        for _ in range(self.count):
            _,bill_name,amount=self._rotate_one()
            paid_bills.append((bill_name,amount))
        return paid_bills    



#Singly Linked List (Passbook)
class SLLNode:
    def __init__(self,transaction):
        self.data=transaction
        self.next=None

#Dynamic Singly Linked List storing a customer's transaction history.
class StatementLinkedList:
    def __init__(self):
        self.head=None

    def append(self,transaction):
        new_node=SLLNode(transaction)
        if not self.head:
            self.head=new_node
            return
        curr=self.head
        while curr.next:
            curr=curr.next
        curr.next=new_node

    #Reverses list in-place so newest transactions show first
    def reverse(self):
        prev=None
        curr=self.head
        while curr:
            nxt=curr.next
            curr.next=prev
            prev=curr
            curr=next
        self.head=prev

    def display(self):
        if not self.head:
            print(" No Transactions yet")
            return
        curr=self.head
        while curr:
            print(f" -> {curr.data}")
            curr=curr.next        




