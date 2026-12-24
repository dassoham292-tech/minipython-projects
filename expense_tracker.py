import pandas as pd
import os
file="expenses.csv"
cols=["item","category","amount"]
if os.path.exists(file):
    df=pd.read_csv(file)
else:
    df=pd.DataFrame(columns=cols)
while True:
    print("\n---expense tracker---")
    print("1.add expense")
    print("2.show all")
    print("3.total spent")
    print("4.by category")
    print("5.delete list")
    print("6.exit")
    choice=input("choose: ")

    if choice =="1":
        item=input("item: ")
        cat=input("category: ")
        amount=input("amount: ")
        df.loc[len(df)]=[item,cat,amount]
        df.to_csv(file,index=False)
        print("added")
    elif choice=="2":
        if df.empty:
            print("no expenses yet")
        else:
            print(df)
    elif choice=="3":
        total=df["amount"].sum()
        print("total spent: Rs",total)
    elif choice=="4":
        by=df.groupby("category")["amount"]
        print(by.sum().to_frame())
    elif choice=="5":
        if df.empty:
            print("nothing to delete")
        else:
            df=df.drop(len(df)-1)
            df.to_csv(file,index=False)
            print("delete last one")
    elif choice=="6":
        print("bye!")
        break
    else:
        print("wrong choice")
