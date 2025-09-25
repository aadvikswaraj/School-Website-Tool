from functools import reduce
import time

sdata = []
s2data = []
for i in range(10):
    s = time.time()
    num = 1234
    fnum = num
    while fnum >= 10:
        fnum = fnum // 10
    print(fnum)
    print(num%10)
    sdata.append(time.time()-s)

    s2 = time.time()
    print(str(num)[0])
    print(str(num)[len(str(num))-1])
    s2data.append(time.time()-s2)

print(reduce(lambda x, y: x+y, sdata)/10)
print(reduce(lambda x, y: x+y, s2data)/10)