#Programlama 1 - Carpim Tablosu Odevi

print("Carpim Tablosu")
print(" ")  #baslik carpim tablosu altina bosluk.

for i in range(1, 11):
    for j in range(1, 11):
        print(str(i) + "x" + str(j) + "=" + str(i * j))
    print("----------")  #distaki dongunun icine gecip sonraki i'ye gecmeden once cizgi cekmek icin.