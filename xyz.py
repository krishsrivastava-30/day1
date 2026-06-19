class BankAccount:
    def withdrow(self,ammount):
        self.balance -= ammount
        return self.balance
    def __str__(self):
        return f"(self.owner): RS {self.balance}"
tom = BankAccount("Tom",3000)
print(tom)