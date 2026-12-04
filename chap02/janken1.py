import random

win = 0
lose = 0
even = 0
while True:
    print(f"勝ち:{win} 負け:{lose} あいこ{even}")
    while True: #プレイヤー入力のループ
        print("グー:r チョキ:s パー:p 終了:q")
        you = input("あなたの出す手を入力してください")
        if you == 'r' or you == 's' or you == 'p' or you == 'q':
            break
        else:
            print("'r'か'p'か's'か'q'を入力してください")
    #whileループの終わり(プレイヤー入力部分)
    if you == 'r':
        print("あなたはグーを出しました")
    if you == 'p':
        print("あなたはパーを出しました")
    if you == 's':
        print("あなたはチョキを出しました")
    if you == 'q':
        print("ゲームを終了します")
        break
    #コンピュータの手を決める
    r = random.randint(1, 3)
    if r == 1:
        print("computerはグーを出しました")
        com = 'r'
    if r == 2:
        print("computerはパーを出しました")
        com = 'p'
    if r == 3:
        print("computerはチョキを出しました")
        com = 's'
    #勝敗判定
    if you == com: #まずはあいこから判定する
        print("あいこでした")
        even += 1
    else:
        if you == 'r':
            if com == 's':
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1

        if you == 's':
            if com == 'p':
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1

        if you == 'p':
            if com == 'r':
                print("あなたの勝ちです")
                win += 1
            else:
                print("あなたの負けです")
                lose += 1
#whileループの終わり

#プログラムの終わり
