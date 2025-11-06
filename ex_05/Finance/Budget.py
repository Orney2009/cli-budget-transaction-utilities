#!/usr/bin/env python3

import json
import os
from functools import reduce


class Budget:
    def __init__(self, path="./data.json"):
        self._transactions = {}
        self._balance = {"Total": 0}
        try :
            if isinstance(path, str) and path.endswith(".json"):
                self._path = path
                if os.path.isfile(self._path):
                    with open(path, "r") as file:
                        self._data = json.load(file)
                        for transaction in self._data['transactions']:
                            if transaction["category"].capitalize() in self._transactions.keys():
                                self._transactions[transaction["category"].capitalize()].append(transaction["value"])
                            else:
                                self._transactions[transaction["category"].capitalize()] = [transaction["value"]]
                else :
                    with open(path, "w") :
                        self._data = { "transactions":[]}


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
                        print(f"    You received { float(amount) if (float(amount) - int(float(amount)) > 0) else int(float(amount)) } euro{s}")
                    elif float(amount) < 0 :
                        print(f"    You spent { abs(float(amount)) if (float(amount) - int(float(amount)) < 0) else abs(int(float(amount))) } euro{s}")
                    else :
                        print("No transaction. Same balance")
                print()
            else :
                print("No transactions to display")
        except Exception as e:
            print(e)
            exit(84)

    def get_transactions(self):
        return self._transactions

    def get_data(self):
        return self._data

    def get_path(self):
        return self._path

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
                    self._data["transactions"].insert(0, {"value": transaction["value"], "category": transaction["category"].capitalize()})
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

    def get_balance(self):
        s = ""
        if len(self._transactions) == 0:
            balance = ""
        else :
            balance = "To sum up, you have:\n"

            for key, value in self._transactions.items():
                self._balance[key] = reduce(lambda x, y: x + y , value)
                if abs(self._balance[key]) > 1:
                    s = "s"
                balance += f"    exceeded your savings by {abs(self._balance[key])} euro{s} for {key}\n" if self._balance[key] < 0 else f"    saved {self._balance[key]} euro{s} for {key}\n"
                self._balance["Total"] += self._balance[key]
            if abs(self._balance["Total"]) > 1:
                s = "s"
        balance += f"Your current balance is {self._balance['Total']} euro{s}\n"
        return balance

def menu():
    choice = 0
    while choice not in range(1, 5):
        choice = int(input("Choose between :\n 1 - consult my balance\n 2 - add a new transaction\n 3 - consult your transactions history\n 4 - quit\n"))
    return choice

def module(choice, wallet):
    if choice == 1:
        print(wallet.get_balance())
    elif choice == 2:
        category = ""
        valid = False
        while not valid :
            category = input("Specify the category\n")
            if len(category.strip()) != 0 :
                valid = True

        amount = 0
        valid = False
        while not valid:
            amount = input("Specify the amount (it has to be a number)\n")
            if float(amount):
                valid = True

        wallet.add_transaction({"category": category.strip(), "value": float(amount)})
        print("Transaction successfully added\n")
    elif choice == 3:
        print("------Transactions history------")
        if len(wallet.get_category()) == 0:
            print("Your transactions history is empty\n")
        else:
            for category in wallet.get_category():
                print(category)
                wallet.show_transactions(category)

def save(wallet):
    try:
        with open(wallet.get_path(), "r+") as file:
            file.seek(0)
            json.dump(wallet.get_data(), file, indent=4)
    except Exception as e:
        print(e)
        exit(84)


    # for key, value in wallet.get_transactions().items():
    #     # print({ "transactions" : wallet.get_transactions() })
    #     for amount in value:
    #         print({"value": amount, "category": key})

def app():

    wallet = Budget()

    print("------Transactions history------")
    if len(wallet.get_category()) == 0:
        print("Your transactions history is empty\n")
    else:
        for category in wallet.get_category():
            print(category)
            wallet.show_transactions(category)

    while True:
        choice = 0
        while choice not in range(1,5):
            choice = menu()
        if choice != 4 :
            module(choice, wallet)
        else :
            save(wallet)
            print("-----Thanks for using our CLI wallet-----")
            exit(0)

app()
