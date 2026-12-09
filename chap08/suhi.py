year = str(input("生まれた年を西暦で入力してください"))
month = str(input("生まれた月を入力してください"))
day = str(input("生まれた日を入力してください"))

num = 0
suhi = 0
for i in range(len(year)):
    num += int(year[i])
for i in range(len(month)):
    num += int(month[i])
for i in range(len(day)):
    num += int(day[i])
tmp = str(num)
while num > 9:
    for i in range(len(tmp)):
        suhi += int(tmp[i])
    if suhi < 10:
        break
    else:
        tmp = str(suhi)
        suhi = 0
print(f"あなたの運命数は{suhi}です")

// こんなやり方もあります
// unmei = (birthyear + birthmonth + birthday)% 9 +1

