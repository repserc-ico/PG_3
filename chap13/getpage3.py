import requests
url=input("URLを指定してください>>")
begin=int(input("抽出開始位置を入力して下さい>>"))
end=int(input("抽出終了位置を入力して下さい>>"))
res=requests.get(url)
try:
    res.raise_for_status()
except Exception as  exc:
    print(f"問題あり：{exc}")
print(res.text[begin:end])

