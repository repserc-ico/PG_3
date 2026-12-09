seiza=["(none)","山羊","水瓶","魚","牡羊",
       "牡牛","双子","蟹","獅子",
       "乙女","天秤","蠍","射手","山羊" ]
keyword=['(none)', '"I keep ..."(私は守る)',
         '"I solve ..."（私は解明する)',
         '"I believe ..."（私は信じる)',
         '"I exist."(私は存在する)',
         '"I have ..."(わたしは所有する)',
         '"I choose ..."(私は選択する)',
         '"I sense ..."（私は感じる)',
         '"I will ..."(私は～する)',
         '"I analyze ..."（私は分析する)',
         '"I balance ..."（私はバランスをとる)',
         '"I want ..."(私は要求する)',
         '"I experience ..."(私は体験する)',
         '"I keep ... "(私は守る)']
zure=[0,20,19,21,20,21,22,23,23,23,24,23,22]

month=int(input("生まれた月を入力してください"))
day=int(input("生まれた日を入力してください"))

#ここで生まれた日による調整をする(あとでやる)
if day >= zure[month]:
    month += 1

print(f"あなたの星座は{seiza[month]}座です")
print(f"キーワードは{keyword[month]}です")

