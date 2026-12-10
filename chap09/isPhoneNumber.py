def isPhoneNumber(text):    #テキストのp220を参照
    #例) 098-862-5437
    if len(text) != 12:
        return False
    
    for i in range(0,3):
        if not text[i].isdecimal():
            return False
    if text[3] != '-':
        return False
    for i in range(4,7):
        if not text[i].isdecimal():
            return False
    if text[7] != '-':
        return False
    for i in range(8,12):
        if not text[i].isdecimal():
            return False
    return True
#関数isPhoneNumberの終わり

#メイン
string = input("電話番号か調べたい文字列を入れてください")
result = isPhoneNumber(string)
if result == True:
    print("電話番号です")
else:
    print("電話番号ではないみたいです")
#終わり
