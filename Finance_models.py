class Account:
    def __init__(self,acc_id,holder_name,upi_id,balance,min_balance=0):
        self.acc_id=acc_id
        self.holder_name=holder_name
        self.upi_id=upi_id
        self._balance=balance
        self._min_balance=min_balance

    def deposit(self,amount):
        if amount<=0:
            print(f"Warning: Amount can't be Negative number or Zero\nPlease enter the valid amount")
            return False
        self._balance += amount
        return True

    def withdraw(self,amount):
        if amount<=0:
            print(f"Failed: Withdrawal amount must be greater than ₹0.")
            return False
        if (self._balance - amount) < self._min_balance:
            print(f"Failed: Withdrawl violets minimum balance limit of ₹{self._min_balance}.")
            return False
        self._balance -= amount
        return True

    def get_balance(self):
        return self._balance

    def get_min_balance(self):
        return self._min_balance

    def calculate_fee(self):
        return 0

    def display_info(self):
        return f"[Account #{self.acc_id}] {self.holder_name} | UPI: {self.upi_id} | Balance: ₹{self._balance} (Minimum balance: ₹{self._min_balance})"



class SavingsAccount(Account):
    def __init__(self,acc_id,holder_name,upi_id,balance,interest_rate=4.0):
        super().__init__(acc_id,holder_name,upi_id,balance,min_balance=1000)
        self.interest_rate=interest_rate

    def calculate_fee(self):
        return 5

    def dispaly_info(self):
        return super().display_info() + f" | Type: Savings ({self.interest_rate}% Interest)" 


class TradingAccount(Account):
    def __init__(self, acc_id, holder_name, upi_id, balance, demat_id):
        super().__init__(acc_id, holder_name, upi_id, balance,min_balance=500)
        self.demat_id=demat_id

    def calculate_fee(self):
        return 20

    def display_info(self):
        return super().display_info() + f" | Type: Trading (Demat: {self.demat_id})"


class Transaction:
    def __init__(self,tx_id,sender_id,receiver_id,amount,tx_type):
        self.tx_id=tx_id
        self.sender_id=sender_id
        self.receiver_id=receiver_id
        self.amount=amount
        self.tx_type=tx_type

    def __str__(self):
        return f"Tx#{self.tx_id}: {self.tx_type} | From Acc#{self.sender_id} -> To Acc#{self.receiver_id} | ₹{self.amount}"


class stockOrder:
    def __init__(self,order_id,seller_id,stock_symbol,price,quantity):
        self.order_id=order_id
        self.seller_id=seller_id
        self.stock_symbol=stock_symbol
        self.price=price
        self.quantity=quantity

    def __str__(self):
        return f"Order#{self.order_id}: {self.stock_symbol} | Qty: {self.quantity} @ ₹{self.price} (Seller #{self.seller_id})"
            



        

