import random, time

def casper():
    decide = random.randint(1,100)
    print("Casper ... ", end="")
    time.sleep(decide // 20)
    if decide <= 50:
        print("可決")
        return 1
    else:
        print("否決")
        return 0

def balthasar():
    decide = random.randint(1,100)
    time.sleep(decide // 20)
    print("Balthasar ... ", end="")
    if decide % 2 == 1:
        print("可決")
        return 1
    else :
        print("否決")
        return 0

def melchior(gidai):
    decide = random.randint(1,100)
    time.sleep(decide // 20)
    print("Melchior ... ", end="")
    plan = len(gidai) % 2
    if plan == 1:
        if  decide <= 50:
            print("可決")
            return 1
        else:
            print("否決")
            return 0
    else:
        if  decide <= 50:
            print("否決")
            return 0
        else:
            print("可決")
            return 1

#メインルーチン始まり
vote = 0    #多数決決定用
agenda = input("議題はなんですか >>")
print("[審議中]")
vote = casper()
vote += balthasar()
vote += melchior(agenda)
print("[決議]")
print(f"議題「{agenda}」は", end="")
if vote > 1:
    print("可決されました")
else:
    print("否決されました")
#プログラムの終わり
