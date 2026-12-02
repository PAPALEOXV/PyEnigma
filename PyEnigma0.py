byte0=10
file1=open(input(),'rb')
data1=file1.read()
file1.close()
data2=[0]*88
for byte1 in data1:
    if byte1>96:
        byte1-=25
    elif byte1>64:
        byte1-=23
    elif byte1>35:
        byte1-=22
    elif byte1>31:
        byte1-=21
    byte1-=10
    byte2=byte0
    if byte2>71:
        byte2+=25
    elif byte2>41:
        byte2+=23
    elif byte2>13:
        byte2+=22
    elif byte2>10:
        byte2+=21
    data2[byte1]=byte2
    byte0+=1
file2=open(input(),'wb')
file2.write(bytes(data2))
file2.close()