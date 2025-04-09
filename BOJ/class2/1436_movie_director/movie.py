# 종말수는 666
# N번째에 들어간 제목의수 
N = int(input())

if N==0:
    print('666')

# if N>17:
#     if (N-17//9) ==0 or (N-17//9)%2 ==0:
#         print(str(((N-17)//9)+1) +'666'+str(N%9))
#     else:
#         print ( str( int(str((N-17)//9)+'7') ) + (N-17)%9 +'666')

#666xx 이런 숫자 해결해야함 이거는 100개 
#666x 이거는 10개 
#
share = N//20
remainder = N%20 +1
if remainder>=17:
    if share>0:
        print(str(share) +  str((remainder-1)%10) +'666')
    else:
        print(str((remainder-1)%10) +'666')
    
elif 6<remainder<17:
    if share>0:
        print(str(share) + '666' + str(remainder-8))
    else:
        print('666'+str(remainder-8))
    
else:
    pass
    if share>0:
        print(str(share) + str(remainder-1)+'666')
    else:
        print(str(remainder-1)+'666')