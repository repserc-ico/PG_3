okinawa={"県花":"デイゴ","県鳥":"ノグチゲラ",
         "県魚":"タカサゴ","県のお菓子":"タンナファクルー" }

print(list(okinawa.keys()))

search = input("沖縄の何を調べますか？")
if search in okinawa:
    print(f"沖縄の{search}は{okinawa[search]}です")
else:
    print("そのデータはありません")

