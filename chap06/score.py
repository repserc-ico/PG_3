student = ["相沢いわし","伊藤うずら","上野えのき"]
score = [0,0,0]

for i in range(3):
    score[i] = int(input(f"{student[i]}さんの点数を入力してください"))
for i in range(3):
    print(f"{student[i]}さん：{score[i]}点")
