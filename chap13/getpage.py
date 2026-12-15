import requests
r=requests.get("https://automatetheboringstuff.com/files/rj.txt")   #ロミオとジュリエット
#r=requests.get("https://www.gutenberg.org/cache/epub/74/pg74.txt") #トム・ソーヤーの冒険
type(r)
#r.status_code == requests.codes.ok #インタラクティブモードでなら有効
#len(r.text)    #インタラクティブモードでなら有効
print(r.text[:500]) #読み込む文字数を指定
