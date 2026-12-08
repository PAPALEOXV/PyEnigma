byte0=0
byte1=int(input())
file1=open(input(),'rb')
data1=file1.read()
file1.close()
byte2=int(input())
file2=open(input(),'rb')
data2=file2.read()
file2.close()
file3=open(input(),'rb')
data3=list(file3.read())
file3.close()
for byte3 in data3:
    if byte3>96:
        byte3-=24
    elif byte3>64:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=10
    byte3=data2[byte3]
    if byte3>96:
        byte3-=24
    elif byte3>64:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=byte2
    if byte3<10:
        byte3+=89
    byte3-=10
    byte3=data1[byte3]
    if byte3>96:
        byte3-=24
    elif byte3>64:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=byte1
    if byte3<10:
        byte3+=89
    if byte3>72:
        byte3+=24
    elif byte3>42:
        byte3+=22
    elif byte3>10:
        byte3+=21
    data3[byte0]=byte3
    byte2+=1
    if byte2>88:
        byte2-=89
        byte1+=1
    if byte1>88:
        byte1-=89
    byte0+=1
file3=open(input(),'wb')
file3.write(bytes(data3))
file3.close()