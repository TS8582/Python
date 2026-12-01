print('..........1..........')
list = ['abcd',786,2.23,'john',70.2,786,786]
print(list)
tinylist = [123,'joe']
print(tinylist)
print(list[0])
print(list[1:3])
print(list[2:])
print(list*2)

print('..........2..........')
print(list)
list[2] = 'aaaa'
print(list)

print('..........3..........')
print(list)
del list[1]
print(list)

print('..........4..........')
print(list)
list.append('dddd')
print(list)

print('..........5..........')
print(list)
list.insert(2,'eeee')
print(list)

print('..........6..........')
print(list[2])
for e in list:
    print(e)

print('..........7..........')
print(len(list))

print('..........8..........')
print(f'count for 786:{list.count(786)}')