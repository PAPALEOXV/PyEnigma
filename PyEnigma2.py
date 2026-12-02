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
        byte3-=25
    elif byte3>64:
        byte3-=23
    elif byte3>35:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=10
    byte3=data2[byte3]
    if byte3>96:
        byte3-=25
    elif byte3>64:
        byte3-=23
    elif byte3>35:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=byte2
    if byte3<10:
        byte3+=88
    byte3-=10
    byte3=data1[byte3]
    if byte3>96:
        byte3-=25
    elif byte3>64:
        byte3-=23
    elif byte3>35:
        byte3-=22
    elif byte3>31:
        byte3-=21
    byte3-=byte1
    if byte3<10:
        byte3+=88
    if byte3>71:
        byte3+=25
    elif byte3>41:
        byte3+=23
    elif byte3>13:
        byte3+=22
    elif byte3>10:
        byte3+=21
    data3[byte0]=byte3
    byte1+=1
    if byte1>87:
        byte1-=88
        byte2+=1
    if byte2>87:
        byte2-=88
    byte0+=1
file3=open(input(),'wb')
file3.write(bytes(data3))
file3.close()