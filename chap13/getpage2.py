import requests
res=requests.get("https://automatetheboringstuff.com/files/rj.tx")

try:
    res.raise_for_status()
except Exception as  exc:
    print(f"問題あり：{exc}")

#問題がなければ表示する(1735文字あたりから2200文字あたりまで)
print(res.text[1735:2200])

