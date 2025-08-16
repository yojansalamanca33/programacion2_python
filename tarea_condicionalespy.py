N1=float(input("Introdusca la nota 1: "))
N2=float(input("Introdusca la nota 2: "))
N3=float(input("Introdusca la nota 3: "))
NF=N1*0.30+N2*0.30+N3*0.40
if NF <=1.9 :
    print("La nota es defienciente ")
elif NF >= 2.0 and NF<=2.9:
    print("La nota es insuficiente ") 
elif NF>=3.0 and NF<=3.9:
    print("la nota es aceptable")
elif NF>=4.0 and NF==5.0:
    print("La nota es destacable")
print (" su nota final es: :D",NF)        




