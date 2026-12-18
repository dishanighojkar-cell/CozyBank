
balance = 1000.00
kyc_documents = {}


def check_balance():
    print("checking balance...")
    print(f"your current balance is {balance}")
    print("=========================================")


def deposit(amt):
    global balance
    if amt > 0:
        balance += amt
        print(f"Deposited {amt} in your account")
    else:
        print("cant deposit")

    print("=========================================")


def withdraw(take):
    global balance
    if take <= 0:
        print("cant Withdraw a negative or zero amount")
    elif take > balance:
        print("insufficient balance")
    else:
        balance -= take
        print(f"withdrawn {take} from your account")

    print("=========================================")


def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)

    print("=========================================")


def check_kyc():
    if len(kyc_documents) == 0:
        print("kyc not done")
    else:
        for doc in kyc_documents:
            print(f"{doc}: {kyc_documents[doc]}")


if __name__ == "__main__":
    print("welcome to our Banking Application")
    print("=========================================")

    while True:
        print("1. Check Balance.")
        print("2. Deposit Money.")
        print("3. Withdraw Money.")
        print("4. check kyc.")
        print("5. update kyc")
        print("6. Quit.")
        print("only write choices in digits")

        choice = input("Enter your choice (1-4): ")
        print("=========================================")

        if choice == '1':
            check_balance()

        elif choice == '2':
            amt = int(input("enter your amount to deposit:"))
            deposit(amt)

        elif choice == '3':
            take = int(input("enter your amount to withdraw:"))
            withdraw(take)

        elif choice == '4':
            check_kyc()

        elif choice == '5':
            kyc_docs = {}
            n_documents = int(input("Enter number of documents you want to add:"))

            for i in range(n_documents):
                key = input("Enter the document type:")
                value = input('Enter a document number: ')
                kyc_docs[key] = value
            update_kyc(kyc_docs)
            print(f"kyc updated")

        elif choice == '6':
            break

        else:
            print("invalid syntax")

    print("thank you for banking with us")
