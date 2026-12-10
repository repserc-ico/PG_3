import re

string = input("調べたい文字列を入力してください")
pattern = re.compile(r'\d{3}-\d{3}-\d{4}')
match = pattern.search(string)

if match == None:
    print("電話番号はないようです")
else:
    print(f"{match.group()}が電話番号です")
