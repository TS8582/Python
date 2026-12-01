height = float(input('請輸入身高(公分):'))
weight = float(input('請輸入體重(公斤):'))
bmi = weight / (height / 100 * height / 100)
msg = ''
if 18.5 > bmi > 0:
    msg = '體重過輕'
elif bmi < 24:
    msg = '正常範圍'
elif bmi < 27:
    msg = '稍重'
elif bmi < 30:
    msg = '輕度肥胖'
elif bmi < 35:
    msg = '中度肥胖'
else:
    msg = '重度肥胖'

print(f'BMI值為{bmi:.2f}，屬{msg}')