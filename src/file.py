class car:
    def_init_("self brand,model,year")
    self.brand = brand
    self.model = model
    self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, year: {self.year}")
        
        car1 = car("Toyota", "corolla", "2018")
        car2 = car("Honda", "civic", "2023")

        car2.display_info()
        print(car1.brand)
        



class BankAccount():
    def_init_("self, owner," balance=0)
    self.owner = owner
    self.balance = balance

    def Deposited("self, amount"):
        self.balance += amount
        print(f"Deposited{amount} into owners{self.owner} account. New balance:{self.balance}")

    def Withdrew("self, amount"):
        self.balance >=amount
        self.balance +=amount 
        print(f"withdrew{amount} from owners{self.owner} account. New balance:{self.balance}")

    account1 = BankAccount("Rashman")
    account2 = BankAccount("david", 10,000)

    account1.deposit(10000)
    account2.withdraw(2000)