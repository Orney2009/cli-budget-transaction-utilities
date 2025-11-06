class Budget:
    def __init__(self):
        self._transactions = []

    def show_transactions(self):
        try:
            if len(self._transactions) > 0:
                for amount in self._transactions:
                    s = ""
                    if abs(float(amount)) > 1:
                        s = "s"
                    if float(amount) > 0:
                        print(f"You received { float(amount) if (float(amount) - int(float(amount)) > 0) else int(float(amount)) } euro{s}")
                    elif float(amount) < 0 :
                        print(f"You spent { abs(float(amount)) if (float(amount) - int(float(amount)) < 0) else abs(int(float(amount))) } euro{s}")
                    else :
                        print("No transaction. Same balance")
            else :
                print("No transactions to display")
        except Exception as e:
            print(e)
            exit(84)

    def add_transaction(self, transaction):
        try:
            if float(transaction):
                self._transactions.append(transaction)
            else:
                raise Exception("Not numerical value given")

        except Exception as e:
            print(e)
            exit(84)

    def add_transactions(self, transactions):
        try:
            if isinstance(transactions, list):
                for amount in transactions:
                    self.add_transaction(amount)
            else:
                raise Exception("The transactions should be in a list object")

        except Exception as e:
            print(e)
            exit(84)



flow = [512, 42.08, -12, 1, -1]
wallet = Budget()
wallet.add_transactions(flow)
wallet.show_transactions()