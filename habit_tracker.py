import json
import os
from datetime import date, timedelta
FILE="habits.json"
habits={}
if os.path.exists(FILE):
    try:
        with open(FILE,"r") as f:
            habits=json.load(f)
        print(f"loaded {len(habits)} habit(s)")
    except (json.JSONDecodeError, OSError) as e:
        print(f"Could not load save file: {e}")

def save():
    try:
        with open(FILE,"w") as f:
            json.dump(habits, f, indent=4)
    except OSError as e:
        print(f"Failed to save: {e}")

def ask(text):
    return input(text).strip().title()

def get_streak(dates):
    done=set(dates)
    day=date.today()

    if  day.isoformat() not in done:
        day -= timedelta(days=1)
    streak=0

    while day.isoformat() in done:
        streak+=1
        day -=timedelta(days=1)
    return streak

def show_habit(name):
    today=date.today().isoformat()
    dates=habits[name]
    status="pending"
    if today in dates:
        status="done"
    streak=get_streak(dates)
    total=len(dates)
    print(f"{name:<15} {status:<8}",end=" ")
    print(f"streak: {streak:<3} total:{total}")

while True:
    print("\n1. add habit\n2. mark done today\n3. view habits\n4. delete habit\n5. delete")
    choice=input("choose an option: ").strip()
    today=date.today().isoformat()

    if choice =="1":
        name=ask("habit name: ")
        if name=="":
            print("name cannot be empty: ")
        elif name in habits:
            print("habit already exists")
        else:
            habits[name]=[]
            save()
            print(f"habit '{name}' added!")

    elif choice=="2":
        name=ask("habit name: ")
        if name not in habits:
            print("habit not found")
        elif today in habits[name]:
            print("already marked done today")
        else:
            habits[name].append(today)
            save()
            streak=get_streak(habits[name])
            print("great job!")
            print(f"streak: {streak} day(s)")

    elif choice=="3":
        if len(habits) ==0:
            print("no habits yet")
        else:
            print(f"\ntoday: {today}")
            print("-"*40)
            for name in habits:
                show_habit(name)

    elif choice=="4":
        name=ask("delete habit: ")
        if name in habits:
            q=f"delete '{name}' (y/n):"
            sure=input(q).strip().lower()
            if sure =="y":
                del habits[name]
                save()
                print("deleted")
            else:
                print("cancelled")
        else:
            print("habit not found")
    elif choice=="5":
        print("keep going")
        break
    else:
        print("invalid choice! ")
