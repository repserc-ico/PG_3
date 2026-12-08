#関数あいさつ
def aisatu(jikan):
    if jikan == 1:
        callback = "おはよう！"
    if jikan == 2:
        callback = "こんにちは！"
    if jikan == 3:
        callback = "こんばんは！"
    if jikan == 4:
        callback = "おやすみなさい"
    return callback
#関数aisatuの終わり

#メインルーチン
name = input("名前を教えてください")
timing = int(input("今のだいたいの時間を教えてください"))
#ここで関数を呼び出して、結果をgreetingに代入
greeting = aisatu(timing)

print(f"{name}さん、{greeting}")

#処理の終わり
