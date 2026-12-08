#関数あいさつ
def aisatu(namae, jikan):
    if jikan == 1:
        print(f"{namae}さん、おはよう！")
    if jikan == 2:
        print(f"{namae}さん、こんにちは！")
    if jikan == 3:
        print(f"{namae}さん、こんばんは！")
    if jikan == 4:
        print(f"{namae}さん、おやすみなさい")
#関数aisatuの終わり

#メインルーチン
name = input("名前を教えてください")
timing = int(input("今のだいたいの時間を教えてください"))
#ここで関数を呼び出す
aisatu(name, timing)
#処理の終わり
