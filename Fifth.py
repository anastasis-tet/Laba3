class BankAccount:
    def __init__(self, initial_balance):
        self._balance = initial_balance 
    
    @property
    def balance(self):
        return self._balance
    
    @balance.setter
    def balance(self, amount):
        if amount < 0:
            print("Ошибка: Баланс не может быть отрицательным!")
        else:
            self._balance = amount
    
    @property
    def balance_in_dollars(self):
        return self._balance / 90


account = BankAccount(1000)

print("ПРОСМОТР БАЛАНСА")
print(f"Баланс в рублях: {account.balance} руб.")
print(f"Баланс в долларах: {account.balance_in_dollars:.2f} $")
print()

print("ПОПЫТКА СНЯТЬ ДЕНЬГИ")
account.balance = 500
print(f"Новый баланс: {account.balance} руб.")
print(f"В долларах: {account.balance_in_dollars:.2f} $")
print()

print("ПОПЫТКА УЙТИ В МИНУС")
account.balance = -100  
print(f"Баланс остался: {account.balance} руб.")