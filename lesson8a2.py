print("enter an number (numetor): ")
numerator=int(input())
print("enter  an number (denominator): ")
denominator=int(input())
if numerator%denominator==0:
    print("\n "+ str(numerator)+" is divisble by" +str(denominator))
else:
    print("\n "+ str(numerator)+"is not divisble by" +str(denominator))