 import math

def case13():
    print("1-katet(a), 2-gipotenuza(c), 3-balandlik(h), 4-yuza(S)")
    t = int(input("Qaysi berilgan (1-4): "))
    
    if t == 1:
        a = float(input("a="))
        c = a * math.sqrt(2)
        h = c / 2
        S = c * h / 2
    elif t == 2:
        c = float(input("c="))
        a = c / math.sqrt(2)
        h = c / 2
        S = c * h / 2
    elif t == 3:
        h = float(input("h="))
        c = 2 * h
        a = c / math.sqrt(2)
        S = c * h / 2
    elif t == 4:
        S = float(input("S="))
        c = math.sqrt(4*S)
        h = c / 2
        a = c / math.sqrt(2)
    
    print("a=", a, "c=", c, "h=", h, "S=", S)
    
    
    
    
    
    
    def case14():
    print("1-a, 2-R1, 3-R2, 4-S")
    t = int(input("Qaysi berilgan: "))
    
    if t == 1:
        a = float(input("a="))
        R1 = a * math.sqrt(3) / 6
        R2 = 2 * R1
        S = a*a*math.sqrt(3)/4
    elif t == 2:
        R1 = float(input("R1="))
        a = R1 * 6 / math.sqrt(3)
        R2 = 2 * R1
        S = a*a*math.sqrt(3)/4
    elif t == 3:
        R2 = float(input("R2="))
        R1 = R2 / 2
        a = R1 * 6 / math.sqrt(3)
        S = a*a*math.sqrt(3)/4
    elif t == 4:
        S = float(input("S="))
        a = math.sqrt(4*S/math.sqrt(3))
        R1 = a * math.sqrt(3) / 6
        R2 = 2 * R1
    
    print("a=", a, "R1=", R1, "R2=", R2, "S=", S)
    
    
    
    
    
    
    def case15():
    qiymatlar = {
        1:"g'isht",2:"olma",3:"chillak",4:"qarg'a",
        11:"valet",12:"dama",13:"qirol",14:"tuz"
    }
    
    n = int(input("N (6-14): "))
    m = int(input("M (1-4): "))
    
    if n <= 10:
        nom = str(n)
    else:
        nom = qiymatlar[n]
    
    tur = qiymatlar[m]
    
    print(nom, tur)
    
    
    
    
    
    def case16():
    n = int(input("20-69 son kiriting: "))
    onlar = ["yigirma","o'ttiz","qirq","ellik","oltmish"]
    birlik = ["","bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz"]
    
    print(onlar[n//10 - 2], birlik[n%10], "yosh")
    
    
    
    
    def case17():
    n = int(input("10-40: "))
    onlar = ["o'n","yigirma","o'ttiz","qirq"]
    birlik = ["","bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz"]
    
    print(onlar[n//10 -1], birlik[n%10], "ta masala")
    
    
    
    
    
    
    def case18():
    n = int(input("100-999: "))
    yuz = ["","bir","ikki","uch","to'rt","besh","olti","yetti","sakkiz","to'qqiz"]
    onlar = ["","o'n","yigirma","o'ttiz","qirq","ellik","oltmish","yetmish","sakson","to'qson"]
    
    print(yuz[n//100], "yuz", onlar[(n//10)%10], yuz[n%10])
    
    
    
    def case19():
    yil = int(input("Yil: "))
    rang = ["yashil","qizil","sariq","oq","qora"]
    hayvon = ["sichqon","sigir","yo'lbars","quyon","ajdar",
              "ilon","ot","qo'y","maymun","tovuq","it","to'ng'iz"]
    
    r = rang[yil % 5]
    h = hayvon[yil % 12]
    
    print(r, h, "yili")
    
    
    
    def case20():
    d = int(input("Kun: "))
    m = int(input("Oy: "))
    
    if (m==3 and d>=21) or (m==4 and d<=19):
        print("Qo'y")
    elif (m==4 and d>=20) or (m==5 and d<=20):
        print("Buzoq")
    elif (m==5 and d>=21) or (m==6 and d<=21):
        print("Egizaklar")
    elif (m==6 and d>=22) or (m==7 and d<=22):
        print("Qisqichbaqa")
    elif (m==7 and d>=23) or (m==8 and d<=22):
        print("Arslon")
    elif (m==8 and d>=23) or (m==9 and d<=22):
        print("Parizod")
    elif (m==9 and d>=23) or (m==10 and d<=22):
        print("Tarozi")
    elif (m==10 and d>=23) or (m==11 and d<=21):
        print("Chayon")
    elif (m==11 and d>=22) or (m==12 and d<=21):
        print("O'qotar")
    elif (m==12 and d>=22) or (m==1 and d<=19):
        print("Echki")
    elif (m==1 and d>=20) or (m==2 and d<=18):
        print("Qovg'a")
    elif (m==2 and d>=19) or (m==3 and d<=20):
        print("Baliq")