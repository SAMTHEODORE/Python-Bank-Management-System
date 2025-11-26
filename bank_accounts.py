class BankAccoount:
    def __init__(self,initial_amount,acct_name):
        self.balance = initial_amount
        self.name = acct_name
        print(
            f"\nAccount '{self.name}' created.\nBalance = ${self.balance:.2f}"
        )


# get_balance

    def get_balance(self):
        print(f"\nAccount '{self.name}'balance = ${self.balance:.2f}")


# Deposit

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("\nDeposit Complete.")
        self.get_balance()


# widthrawal


    def widthrawal(self,amount):
        if self.balance >= amount:
            self.balance = self.balance - amount
            print("\n Widthrawal Complete")
            self.get_balance()

        else:
            print(f"\nSorry, Account '{self.name}' Only has a Balance of ${self.balance:.2f}")



    # def tranfer(self, amount, account):
    #     try:
    #         print('\n************\n\n Begining Tranfer.. ')
    #         self.widthrawal(amount)
    #         account.deposit(amount)
    #         print('\nTransfer complete!\n\n***********')
        

    #     except wi

        