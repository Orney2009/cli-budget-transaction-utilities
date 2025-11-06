import json

class Budget:
    def __init__(self, path=""):
        self._transactions = {}
        try :
            if isinstance(path, str) and (path.endswith(".json") or path == ""):
                self._path = path
                if self._path != "":
                    with open(path, "r") as file:
                        data = json.load(file)
                        for transaction in data['transactions']:
                            if transaction["category"].capitalize() in self._transactions.keys():
                                self._transactions[transaction["category"].capitalize()].append(transaction["value"])
                            else:
                                self._transactions[transaction["category"].capitalize()] = [transaction["value"]]
            else :
                raise Exception("The path parameter must be a string and point to a json file")
        except Exception as e:
            print(e)
            exit(84)

    def show_transactions(self, _category):
        try:
            if len(self._transactions[_category]) > 0:
                for amount in self._transactions[_category]:
                    s = ""
                    if abs(float(amount)) > 1:
                        s = "s"
                    if float(amount) > 0:
                        print(f"You received { float(amount) if (float(amount) - int(float(amount)) > 0) else int(float(amount)) } euro{s}")
                    elif float(amount) < 0 :
                        print(f"You spent { abs(float(amount)) if (float(amount) - int(float(amount)) < 0) else abs(int(float(amount))) } euro{s}")
                    else :
                        print("No transaction. Same balance")
                print()
            else :
                print("No transactions to display")
        except Exception as e:
            print(e)
            exit(84)

    def get_category(self):
        return [ _category for _category in self._transactions.keys() ]

    def add_transaction(self, transaction):
        try:
            if isinstance(transaction, dict):
                if float(transaction["value"]):
                    if transaction["category"].capitalize() in self._transactions.keys():
                        self._transactions[transaction["category"].capitalize()].append(transaction["value"])
                    else:
                        self._transactions[transaction["category"].capitalize()] = [transaction["value"]]
                else:
                    raise Exception("Not numerical value given")

            else:
                raise Exception("Transaction must be a dictionary")

        except Exception as e:
            print(e)
            exit(84)

    def add_transactions(self, transactions):
        try:
            if isinstance(transactions, list):
                for transaction in transactions:
                    self.add_transaction(transaction)
            else:
                raise Exception("The transactions should be in a list object")

        except Exception as e:
            print(e)
            exit(84)



# wallet = Budget()
# wallet = Budget("./data.json")
# for category in wallet.get_category():
#     print(category)
#     wallet.show_transactions(category)
#
# wallet.add_transactions([{"value": -1234, "category": "transport"}, {"value": "1.c2034", "category": "salary"}])
#
# for category in wallet.get_category():
#     print(category)
#     wallet.show_transactions(category)

