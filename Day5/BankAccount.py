class BankAccount:
    #Constructors
    def __init__(self, balance, name):
        self.name = name
        self.__balance = balance  # "private" variable (name mangling)

    # Getter method
    def get_balance(self):
        return self.__balance
    #Setters
    def set_balance(self,amount):
        if amount>0:
            self._balance=amount
        else:
            ("Invalid balance amount")


# main
account = BankAccount(500, "Susanne")
account.set_balance(500)
print(account.get_balance())
print("Total after adding",account.get_balance())