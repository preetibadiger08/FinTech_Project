class StockArrayADT:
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



#Doubly Linked List: Lets user browse monthly statements forward & backward.
class DLLNode:
    def __init__(self,statement_text):
        self.data=statement_text
        self.prev=None
        self.next=None

class MonthlyStatementDLL:
    def __init__(self):
        self.head=None
        self.tail=None

    def append(self,text):
        new_node=DLLNode(text)
        if not self.head:
            self.head=self.tail=new_node
            return
        self.tail.next=new_node
        new_node.prev=self.tail
        self.tail=new_node

    def dispaly_forward(self):
        curr=self.head
        while curr:
            print(f" -> {curr.data}")
            curr=curr.next

    def display_backward(self):
        curr=self.tail
        while curr:
            print(f" <- {curr.data}")
            curr=curr.prev


#Circular Linked List: Loops monthly SIP investments continuously.
class CLLNode:
    def __init__(self,sip_name):
        self.data=sip_name
        self.next=None

class SIPCircularList:
    def __init__(self):
        self.head=None

    def append(self,sip_name):
        new_node=CLLNode(sip_name)
        if not self.head:
            self.head=new_node
            new_node.next=self.head
            return
        curr=self.head
        while curr.next !=self.head:
            curr=curr.next
        curr.next=new_node
        new_node.next=self.head

    def display_cycle(self):
        if not self.head:
            return
        curr=self.head
        while True:
            print(f"  [SIP: {curr.data}] -> ", end=" ")
            curr=curr.next
            if curr == self.head:
                break
        print("(Loop back to start)") 



#Binary Search Tree (Account Directory)
class BSTNode:
    def __init__(self,account):
        self.account=account         # Stores the full Account object (ID, Name, Balance)
        self.left=None               # Link to smaller Account IDs
        self.right=None              # Link to larger Account IDs

#Stores accounts sorted by acc_id for fast O(log n) lookup & sorted audit.
class AccountBST:
    def __init__(self):
        self.root=None

    def insert(self,account):
        self.root=self._insert_rec(self.root,account)

    def _insert_rec(self,node,account):
        if not node:
            return BSTNode(account)
        if account.acc_id<node.account.acc_id:
            node.left=self._insert_rec(node.left,account)
        elif account.acc_id>node.account.acc_id:
            node.right=self._insert_rec(node.right,account)
        return node

    def search(self,acc_id):
        curr=self.root
        while curr:
            if acc_id == curr.account.acc_id:
                return curr.account
            elif acc_id < curr.account.acc_id:
                curr=curr.left
            else:
                curr=curr.right
        return None

    #Inorder Traversal = Left → Root → Right
    def inorder_audit(self):
        self._inorder_rec(self.root)

    def _inorder_rec(self,node):
        if node:
            self._insert_rec(node.left)
            print(" ", node.account.dispaly_info())
            self._inorder_rec(node.right)



#Maps UPI IDs (e.g., 'rahul@upi') to Account objects in O(1) average time
class UPIHashTable:
    def __init__(self,size=10):
        self.size=size
        self.table=[[] for _ in range(size)]

    def _hash_function(self,upi_id):
        total=sum(ord(ch) for ch in upi_id.lower())
        return total % self.size

    def insert(self,upi_id,account):
        index=self._hash_function(upi_id)
        for pair in self.table[index]:
            if pair[0] == upi_id.lower():
                pair[1] = account
                return
        self.table[index].append([upi_id.lower(),account])

    def lookup(self,upi_id):
        index=self._hash_function(upi_id)
        for pair in self.table[index]:
            if pair[0] == upi_id.lower():
                return pair[1]
        return None                

#Min-Heap Priority Queue (Stock Order Book)
#Keeps the cheapest StockOrder at index 0 so buyers get the best price first.
class SellOrderMinHeap:
    def __init__(self):
        self.heap=[]

    def push_order(self,stock_order):
        self.heap.append(stock_order)
        self.heapify_up(len(self.heap) - 1)

    def pop_cheapest_order(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        cheapest = self.heap[0]
        self.heap[0]=self.heap.pop()
        self.heapify_down(0)
        return cheapest

    def _heapify_up(self,idx):
        parent=(idx-1)//2
        if idx > 0 and self.heap[idx].price<self.heap[parent].price:
            self.heap[idx], self.heap[parent] =self.heap[parent], self.heap[idx]
            self._heapify_up(parent)

    def _heapify_down(self,idx):
        smallest=idx
        left=2*idx+1
        right=2*idx+2
        if left < len(self.heap) and self.heap[left].price < self.heap[smallest].price:
            smallest = left
        if right < len(self.heap) and self.heap[right].price < self.heap[smallest].price:
            smallest = right
        if smallest != idx:
            self.heap[idx], self.heap[smallest] = self.heap[smallest], self.heap[idx]
            self._heapify_down(smallest)                        



#Adjacency-list Graph tracking transfers between accounts for fraud detection.
class MoneyFlowGraph:
    def __init__(self):
        self.adj={}           #dictionary that stores each Account ID as a key, and a list of every Account ID they sent money to as the value.

    def add_transfer_edge(self,from_id,to_id):
        if from_id not in self.adj:
            self.adj[from_id] = []
        if to_id not in self.adj:
            self.adj[to_id] = []
        if to_id not in self.adj[from_id]:
            self.adj[from_id].append(to_id)

    def trace_bfs(self,start_id):
        if start_id not in self.adj:
            return []
        visited = set([start_id])
        queue = [start_id]
        trail = []
        while queue:
            curr = queue.pop(0)
            trail.append(curr)
            for neighbor in self.adj[curr]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return trail


    def trace_dfs(self,start_id,visited=None,trail=None):
        if start_id not in self.adj:
            return []
        if visited is None:
            visited = set()
            trail = []
        visited.add(start_id)
        trail.append(start_id)
        for neighbor in self.adj[start_id]:
            if neighbor not in visited:
                self.trace_dfs(neighbor, visited, trail)
        return trail                        








