import random

#ポイントの初期化
win = 0  
lose = 0
for i in range(1,11):
    #コンピュータの出す手を決定
    com = random.randint(1,3)

    while True: #プレイヤー入力のループ
        print("グー:1 チョキ:2 パー:3 終了:0")
        you = int(input("あなたの出す手を入力してください"))
        if you >= 0 and you < 4:
            break
        else:
            print("正しい値を入力してください")
    #whileループの終わり(プレイヤー入力部分)

    if you == 0:    #途中終了は1ポイントマイナスされる
        print("1ポイント返上して、ゲームを途中終了します。")
        win -= 1
        break

    #コンピュータの手を表示する
    if com == 1:
        print("コンピュータはグーを出しました")
    elif com == 2:
        print("コンピュータはチョキを出しました")
    else:
        print("コンピュータはパーを出しました")
    #勝敗判定
    if you == com:
        print("あいこです")
    else:
        if you == 1:
            if com == 2:
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1
        if you == 2:
            if com == 3:
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1
        if you == 3:
            if com == 1:
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1
#forループの終わり

#結果発表
print("### 結果発表 ###")
print(f"{win}勝 {lose}敗")
if win == lose:
    print("惜しい！引き分けです")
else:
    if win > lose:
        print("やりました！あなたの勝ちです")
    else:
        print("あなたは負けました…")
#プログラムの終わり
