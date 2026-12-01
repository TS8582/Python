select = input('要轉換 (1) 公尺 -> 英尺  (2) 公斤 -> 英磅：')
if select == '1':
    num = float(input('請輸入要轉換的數字：'))
    print(f'{num:.6f}公尺 = {num * 3.28:.6f}英尺')
elif select == '2':
    num = float(input('請輸入要轉換的數字：'))
    print(f'{num:.6f}公斤 = {num * 2.2:.6f}英磅：')
else:
    print('無此選項')