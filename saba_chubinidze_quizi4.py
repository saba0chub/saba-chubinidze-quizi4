file1 = open("titanic.txt", "r")
titanic_list = []
kaci = 0
qali = 0
raodenoba = 0

qali_0 = 0
kaci_0 = 0

kaci_1 = 0
qali_1 = 0

bileti3 = 0
bileti2 = 0
bileti1 = 0

bileti3_fasi = 0
bileti2_fasi = 0
bileti1_fasi = 0


for i in file1:
    a = i.strip().split(",")

    if a[4] == "male":
        kaci += 1

        if a[1] == "0":
            kaci_0 += 1

        elif a[1] == "1":
            kaci_1 += 1


    elif a[4] == "female" :
        qali += 1
        if a[1] == "0":
            qali_0 += 1
        elif a[1] == "1":
            qali_1 += 1


    if a[2] == "3":
        bileti3 += 1
        bileti3_fasi += float(a[-3])
    elif a[2] == "2":
        bileti2 += 1
        bileti2_fasi += float(a[-3])
    elif a[2] == "1":
        bileti1 += 1
        bileti1_fasi += float(a[-3])

raodenoba = kaci + qali

dict = {
    "mgzavrebis raodenoba ":{
        "qali": qali,
        "kaci": kaci,
        "qali_%": int((qali*100)/raodenoba),
        "kaci_%": int((kaci*100)/raodenoba)

    }

}

print(" ")
print(" ")
print(dict)
print(" ")
print(f"mkvdari kacebis %uli raodenobaa {int((kaci_0*100)/kaci)}%")
print(f"mkvdari qalebis %uli raodenobaa {int((qali_0*100)/qali)}%")
print(" ")
print(f"gadarchenili kacebis raodenobaa {int((kaci_1*100)/kaci)}%")
print(f"gadarchenili qalebis raodenobaa {int((qali_1*100)/qali)}%")
print(" ")
biletebis_r = bileti3 + bileti2 + bileti1
print(f"3 klasis bileti raodenobaa {bileti3} - {int((bileti3 * 100) / biletebis_r)}%")
print(f"2 klasis bileti raodenobaa {bileti2} - {int((bileti2 * 100) / biletebis_r)}%")
print(f"1 klasis bileti raodenobaa {bileti1} - {int((bileti1 * 100) / biletebis_r)}%")
print(" ")
print(f" 3 klasis sashualo {bileti3_fasi / bileti3}")
print(f" 2 klasis sashualo {bileti2_fasi / bileti2}")
print(f" 1 klasis sashualo {bileti1_fasi / bileti1}")

print(" ")

print(dict["mgzavrebis raodenoba "]["qali"])

#1) arsebobs 3 rejimi ("r", "w", "a")
#2) axals fails sheqmnis
#3) tuple shi yvelaferi ucvlelia
#4) key