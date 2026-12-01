ch_score = input('請輸入國文成績:')
math_score = input('請輸入數學成績:')
eng_score = input('請輸入英文成績:')
print(f'{ch_score}:{math_score}:{eng_score}')
# print(type(ch))
sum = int(ch_score) + int(math_score) + int(eng_score)
print(sum)
avg = sum / 3
print(f'成績總分:{sum},平均成績:{avg:.3f}')