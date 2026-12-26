from datetime import date
from Finance_models import SavingsAccount, TradingAccount, Transaction, stockOrder
from data_structures import (
    StockArrayADT, PortfolioSorter, ActionStack,
    PaymentLinearQueue, AutoPayCircularQueue,
    StatementLinkedList, MonthlyStatementDLL, SIPCircularList,
    AccountBST, UPIHashTable, SellOrderMinHeap, MoneyFlowGraph
)

class FinTechSystem:
    def __init__(self):
        #Customer & Account Storage
        self.all_account = []
        self.account_bst = AccountBST()
        self.upi_table = UPIHashTable(size=10)
        
        #Payments, History & Undo Tools
        self.payment_queue = PaymentLinearQueue(50)
        self.autopay_queue = AutoPayCircularQueue(10)
        self.undo_stack = ActionStack(50)
        self.statements = {}
        self.monthly_dll = MonthlyStatementDLL()
        self.sip_cycle = SIPCircularList()
        
        #Stock Exchange & Fraud Detection
        self.watchlist = StockArrayADT(capacity=10)
        self.order_book = SellOrderMinHeap()
        self.fraud_graph = MoneyFlowGraph()
        
        #Automatic ID Counters
        self.acc_counter = 101
        self.tx_counter = 1001
        self.order_counter = 501

    def open_account(self):
        print("\n--- OPEN NEW BANK ACCOUNT ---")
        name = input("Enter Customer Full Name: ")
        upi = input("Create UPI ID (e.g., name@upi): ")
        if self.upi_table.lookup(upi):
            print("Error: UPI ID already taken!")
            return

        bal = float(input("Enter Initial Deposit (₹): "))
        acc_type = input("Type (1 = Savings [Min ₹1000], 2 = Trading [Min ₹500]): ")

        acc_id = self.acc_counter  # Bank assigns Account ID automatically!

        if acc_type == "2":
            if bal < 500:
                print("Error: Trading Account requires at least ₹500.")
                return
            demat = f"DMAT{acc_id}"  # Auto-generates Demat ID too!
            acc = TradingAccount(acc_id, name, upi, bal, demat)
        else:
            if bal < 1000:
                print("Error: Savings Account requires at least ₹1000.")
                return
            acc = SavingsAccount(acc_id, name, upi, bal)

        self.acc_counter += 1  # Increment for the next customer (101 -> 102)
        self.all_account.append(acc)
        self.account_bst.insert(acc)
        self.upi_table.insert(acc.upi_id, acc)
        self.statements[acc.acc_id] = StatementLinkedList()
        print(f"\nAccount Opened Successfully! Your Assigned Account ID is: {acc_id}")
        print(acc.display_info())


    def deposit_or_withdraw(self):
        acc_id = int(input("Enter Account ID: "))
        acc = self.account_bst.search(acc_id)
        if not acc:
            print("Account not found!")
            return
        action = input("1. Deposit Money | 2. Withdraw Money: ")
        amt = float(input("Enter Amount (₹): "))
        if action == "1" and acc.deposit(amt):
            tx = Transaction(self.tx_counter, 0, acc.acc_id, amt, "CASH_DEPOSIT")
            self.tx_counter += 1
            self.statements[acc.acc_id].add_receipt(tx)
            print(f"Deposited ₹{amt}. New Balance: ₹{acc.get_balance()}")
        elif action == "2" and acc.withdraw(amt):
            tx = Transaction(self.tx_counter, acc.acc_id, 0, amt, "CASH_WITHDRAW")
            self.tx_counter += 1
            self.statements[acc.acc_id].add_receipt(tx)
            print(f"Withdrew ₹{amt}. New Balance: ₹{acc.get_balance()}")

    def upi_transfer(self):
        print("\n--- INSTANT UPI MONEY TRANSFER ---")
        sender = self.upi_table.lookup(input("Sender UPI ID: "))
        receiver = self.upi_table.lookup(input("Receiver UPI ID: "))
        amount = float(input("Amount to send (₹): "))
        if not sender or not receiver or sender.acc_id == receiver.acc_id:
            print("Error: Invalid Sender/Receiver UPI ID!")
            return
        fee = sender.calculate_fee()
        if sender.withdraw(amount + fee):
            receiver.deposit(amount)
            tx = Transaction(self.tx_counter, sender.acc_id, receiver.acc_id, amount, f"UPI (Fee ₹{fee})")
            self.tx_counter += 1
            self.payment_queue.enqueue(tx)
            processed_tx = self.payment_queue.dequeue()
            self.undo_stack.push(processed_tx)
            self.statements[sender.acc_id].add_receipt(processed_tx)
            self.statements[receiver.acc_id].add_receipt(processed_tx)
            self.fraud_graph.add_transfer_edge(sender.acc_id, receiver.acc_id)
            print(f"Transfer Complete! {processed_tx}")

    def undo_last_transfer(self):
        last_tx = self.undo_stack.pop()
        if not last_tx:
            print("Nothing to undo!")
            return
        sender = self.account_bst.search(last_tx.sender_id)
        receiver = self.account_bst.search(last_tx.receiver_id)
        if receiver and sender and receiver.withdraw(last_tx.amount):
            sender.deposit(last_tx.amount)
            print(f"Reversed Transaction: {last_tx}")


    def statements_and_sip_menu(self):
        print("\n--- STATEMENTS & SIP INVESTMENTS ---")
        print("1. View Recent Passbook")
        print("2. Record Monthly Account Summary")
        print("3. Browse Monthly Summaries (Oldest & Newest)")
        print("4. Add Monthly Mutual Fund SIP")
        print("5. View Recurring SIP Schedule")
        choice = input("Choose option: ")
        if choice == "1":
            aid = int(input("Enter Account ID: "))
            if aid in self.statements:
                print(f"\nPassbook for Account #{aid} (Newest First):")
                self.statements[aid].display()
            else:
                print("Account not found!")
        elif choice == "2":
            summary = input("Enter Monthly Summary (e.g., 'Dec 2026: Closing ₹30,000'): ")
            self.monthly_dll.append(summary)
            print("Added to Monthly Statement Ledger!")
        elif choice == "3":
            print("\nOldest -> Newest:")
            self.monthly_dll.display_forward()
            print("\nNewest -> Oldest:")
            self.monthly_dll.display_backward()
        elif choice == "4":
            sip = input("Enter Mutual Fund / SIP Name (e.g., 'Nifty 50 Index'): ")
            self.sip_cycle.append(sip)
            print("SIP added to continuous circular cycle!")
        elif choice == "5":
            self.sip_cycle.display_cycle()

    def autopay_menu(self):
        print("\n--- AUTO-PAY RECURRING BILLS (CIRCULAR QUEUE) ---")
        print("1. Schedule New Recurring Bill")
        print("2. Run Auto-Pay for Today's Date")
        print("3. Simulate Specific Day of Month (1-31)")
        print("4. Pay All Scheduled Bills Right Now")
        choice = input("Choose option: ")

        if choice == "1":
            due_day = int(input("Enter Monthly Due Day (1-31): "))
            bill_name = input("Enter Bill Name (e.g., Rent, Wi-Fi): ")
            amount = float(input("Enter Bill Amount (₹): "))
            if self.autopay_queue.enqueue(due_day, bill_name, amount):
                print(f"Scheduled '{bill_name}' (₹{amount}) for day {due_day} every month.")
        elif choice == "2":
            paid = self.autopay_queue.process_by_date(date.today().day)
            print("Bills Paid Today:", paid if paid else "No bills due today.")
        elif choice == "3":
            sim_day = int(input("Enter day to simulate (1-31): "))
            paid = self.autopay_queue.process_by_date(sim_day)
            print(f"Bills Paid for Day {sim_day}:", paid if paid else "No bills due on this day.")
        elif choice == "4":
            paid = self.autopay_queue.pay_all_now()
            print("All Bills Paid Now:", paid if paid else "No bills scheduled.")

    def stock_market_menu(self):
        print("\n--- LIVE STOCK EXCHANGE ---")
        print("1. Add Stock to Watchlist Board (Array ADT)")
        print("2. View & Smart-Search Watchlist (Binary / Linear Search)")
        print("3. List Share for Sale (Push to Min-Heap Order Book)")
        print("4. Buy Cheapest Available Share (Pop from Min-Heap)")
        choice = input("Choose option: ")

        if choice == "1":
            sym = input("Enter Stock Symbol (e.g., TCS): ").upper()
            price = float(input("Enter Current Market Price (₹): "))
            if self.watchlist.insert([sym, price]):
                print(f"Added {sym} @ ₹{price} to Watchlist Board.")
        elif choice == "2":
            if self.watchlist.size == 0:
                print("Watchlist is empty! Add stocks first.")
                return
            self.watchlist.display()
            sym = input("Enter Stock Symbol to search: ")
            idx, stock = self.watchlist.smart_search(sym)
            if stock:
                print(f"Found at Index {idx}: {stock[0]} @ ₹{stock[1]}")
            else:
                print("Stock not found on board.")
        elif choice == "3":
            sid = int(input("Enter Seller Account ID: "))
            if not self.account_bst.search(sid):
                print("Error: Seller Account ID does not exist!")
                return
            s_sym = input("Stock Symbol to Sell: ").upper()
            price = float(input("Asking Price per Share (₹): "))
            qty = int(input("Quantity: "))
            order = stockOrder(self.order_counter, sid, s_sym, price, qty)
            self.order_counter += 1
            self.order_book.push_order(order)
            print(f"Listed in Order Book: {order}")
        elif choice == "4":
            buyer_id = int(input("Enter Buyer Account ID: "))
            buyer = self.account_bst.search(buyer_id)
            if not buyer:
                print("Error: Buyer Account ID does not exist!")
                return
            best_order = self.order_book.pop_cheapest_order()
            if not best_order:
                print("No sell orders available in the market right now.")
                return
            total_cost = (best_order.price * best_order.quantity) + buyer.calculate_fee()
            if buyer.withdraw(total_cost):
                seller = self.account_bst.search(best_order.seller_id)
                if seller:
                    seller.deposit(best_order.price * best_order.quantity)
                self.fraud_graph.add_transfer_edge(buyer.acc_id, best_order.seller_id)
                print(f"Trade Executed! Matched Cheapest Order: {best_order} (Total Paid: ₹{total_cost})")
            else:
                self.order_book.push_order(best_order)

    def admin_diagnostics(self):
        print("\n=== ADMIN & SYSTEM DIAGNOSTICS ===")
        print("\n1. BST Inorder Audit (All Accounts Sorted by ID):")
        if not self.account_bst.root:
            print("  No accounts created yet.")
        else:
            self.account_bst.inorder_audit()

        print("\n2. Sorting Benchmark (Bubble vs Selection Sort by Balance):")
        if len(self.all_account) < 2:
            print("  Create at least 2 accounts to compare sorting algorithms.")
        else:
            sorted_b, comps_b, swaps_b = PortfolioSorter.bubble_sort_by_balance(self.all_accounts)
            _, comps_s, swaps_s = PortfolioSorter.selection_sort_by_balance(self.all_accounts)
            print(f"  Bubble Sort    -> Comparisons: {comps_b}, Swaps: {swaps_b}")
            print(f"  Selection Sort -> Comparisons: {comps_s}, Swaps: {swaps_s}")
            for acc in sorted_b:
                print(f"   * {acc.holder_name} (Acc #{acc.acc_id}): ₹{acc.get_balance()}")

        print("\n3. Fraud Money-Flow Graph (BFS & DFS):")
        if not self.fraud_graph.adj:
            print("  No transfers recorded yet.")
        else:
            suspect_id = int(input("  Enter Account ID to trace money flow from: "))
            print("  BFS Trail (Wave-by-Wave):", self.fraud_graph.trace_bfs(suspect_id))
            print("  DFS Trail (Deep Chain)  :", self.fraud_graph.trace_dfs(suspect_id))

        formula = input("\n4. Validate Tax/EMI Formula Brackets (or press Enter to skip): ")
        if formula:
            valid = ActionStack.check_formula_brackets(formula)
            print("  Formula Valid!" if valid else "  Error: Mismatched Brackets!")

def main():
    app = FinTechSystem()
    while True:
        print("\n==========================================")
        print("  FINTECH & STOCK TRADING ENGINE (LIVE)")
        print("==========================================")
        print("1. Open New Bank / Trading Account")
        print("2. Cash Deposit / Withdraw")
        print("3. Instant UPI Money Transfer")
        print("4. Undo Last UPI Transfer")
        print("5. Passbook, Monthly Statements & SIPs")
        print("6. Auto-Pay Recurring Bills")
        print("7. Live Stock Watchlist & Order Book")
        print("8. Admin Diagnostics & Fraud Tracker")
        print("0. Exit")

        ch = input("Select Option: ")
        if ch == "1":
            app.open_account()
        elif ch == "2":
            app.deposit_or_withdraw()
        elif ch == "3":
            app.upi_transfer()
        elif ch == "4":
            app.undo_last_transfer()
        elif ch == "5":
            app.statements_and_sip_menu()
        elif ch == "6":
            app.autopay_menu()
        elif ch == "7":
            app.stock_market_menu()
        elif ch == "8":
            app.admin_diagnostics()
        elif ch == "0":
            print("Exiting FinTech System. Goodbye!")
            break
        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()               