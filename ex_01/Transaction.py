def show_transactions(transactions):
    try:
        if len(transactions) > 0:
            for amount in transactions:
                s = ""
                if abs(float(amount)) > 1 :
                    s = "s"
                if float(amount) > 0:
                    print(f"You received { float(amount) if (float(amount) - int(float(amount)) > 0) else int(float(amount)) } euro{s}")
                elif float(amount) < 0 :
                    print(f"You spent { abs(float(amount)) if (float(amount) - int(float(amount)) < 0) else abs(int(float(amount))) } euro{s}")
                else :
                    print("No transaction. Same balance")
        else :
            print("Empty array given")
    except Exception as e:
        print(e)
        exit(84)

flow = ["512", 42.08, -12]
show_transactions(flow)
