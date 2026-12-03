import random

print("*** 数当てゲーム ***")
print("1から10までの数を10回以内に当ててください")
score = 5
while True:
    r = random.randint(1, 10) #乱数発生
    for i in range(1,11):
        guess = int(input("数字を入力してください"))
        if guess == 0: #ゲームをやめる
            break
        if guess < r:
            print("あなたの推定値は小さいです")
            score -= 1
        if guess > r:
            print("あなたの推定値は大きいです")
            score -= 1
        if guess == r: #正解した！
            print("正解です！また新しい問題を用意します")
            score += 10 
            break
    #forループの終わり
    if i >= 10:
        print("正解できませんでした。問題をリセットします")
    if guess == 0: #whileループを抜ける判定
        break
#whileループの終わり

#結果発表
print(f"最終結果：{score}点")
print(f"=ゲームを終了します=")

#プログラムの終わり
