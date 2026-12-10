import random

def omikuji(number):   #テキストp89を参考に
    if number == 1:
        return "大吉"
    elif number == 2 or number == 3:
        return "中吉"
    elif number >= 4 and number <= 7:
        return "小吉"
    elif number == 8 or number == 9:
        return "吉"
    elif number == 10:
        return "凶"
#関数omikujiの終わり

#メインルーチン
fortune = random.randint(1,10)
result = omikuji(fortune)
print(f"おみくじの結果は{result}でした")
#プログラムの終わり
