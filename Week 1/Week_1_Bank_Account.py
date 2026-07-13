class BankAccount:
    def __init__(self, name, bsb, account_num, balance=0):
        self.name = name
        self.bsb = bsb
        self.account_num = account_num
        self.balance = balance 
        self.transection_history = []

    def deposit(self, deposit_value):
        self.balance += deposit_value
        self.transection_history.append(deposit_value)
        return self.balance
    
    def widraw(self, widraw_value):
        if self.balance < widraw_value:
            return print("Error. No value avaliable")
        self.balance -= widraw_value
        self.transection_history.append(widraw_value*-1)
        return self.balance
    
    def transfer(self, target_bankaccount, value):
            self.widraw(value)
            target_bankaccount.deposit(value)
    
client_1 = BankAccount("John", 1, 11, 1000)
client_2 = BankAccount("Ana", 2, 22, 2000)

print("first Transaction:")
client_1.transfer(client_2, 500)
print(client_1.balance)
print(client_2.balance, '\n')

print("Second Transaction:")
client_1.transfer(client_2, 500)
print(client_1.balance)
print(client_2.balance, '\n')

print("transaction History:")
print("Client 1: ", client_1.transection_history)
print("Client 2: ", client_2.transection_history)