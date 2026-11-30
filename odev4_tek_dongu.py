#Programlama 1 - 4. ÖDEV: tek döngüyle 1'DEN "n"e kadar olan 
#tüm sayıların toplamı
#çift sayıların toplamı 
#5'İn katı olan sayıların toplamı
#faktöriyel 
#fibonacci serisi 
#altın oran

while True:

    n = int(input("Sayı girin: ")) #kullanıcıdan tam sayı n değerini alır.

    if n <= 0: #n negatif ya da 0 mı diye kontrol eder.
        print("Geçersiz değer, pozitif bir sayı girin.") #hata mesajı.
    
    else: #n sıfır veya pozitifse devam eder.
        toplam = 0 #0'dan n'e kadar sayıların toplamının değişkeni.
        cift_toplam = 0 #çift sayıların toplamının değişkeni.
        besin_kati_toplam = 0 #5'in katlarının toplamının değişkeni.
        faktoriyel = 1 #faktöriyel sonucunun değişkeni.
    
        a = 0 #fibonacci serisinde bir önceki sayıyı tutar.
        b = 1 #fibonacci serisinde bir sonraki sayıyı tutar.
        fib_n = 0 #n. fibonacci sayısını tutar.
        altin_oran = 0.0 #altın oranın değişkeni.
    
        for i in range(1, n + 1): #0'dan n'e kadar tüm sayıları tek döngüde gezer.
            toplam = toplam + i #her sayıyı toplama ekler.
            if i % 2 == 0: #sayı çift mi diye kontrol eder.
                cift_toplam = cift_toplam + i #çiftse çift toplamına ekler.
            if i % 5 == 0: #sayı 5'in katı mı diye kontrol eder.
                besin_kati_toplam = besin_kati_toplam + i #5'in katıysa toplamına ekler.
            faktoriyel = faktoriyel * i #faktöriyeli adım adım hesaplar.
        
            if i == 0: #ilk sayı 0 ise fibonacciyi ayrı ele alır.
                fib_n = 0 # 0. fibonacci sayısı 0'dır.
            else: #i sıfırdan büyükse fibonacci hesabı yapar.
                fib_n = b #n. Fibonacci sayısını belirler.
            
                if i >= 2: #altın oran için en az n>=2 gerekir.
                    altin_oran = b / a #fibonacci sayılarının oranını hesaplar.
                c = a + b #yeni Fibonacci sayısını hesaplar.
                a = b #a değişkenini bir sonraki sayıya taşır.
                b = c #b değişkenini yeni sayıya taşır.
            
        print("Tüm sayıların toplamı:", toplam) #toplamı ekrana yazdırır.
        print("Çift sayların toplamı:", cift_toplam) #çift toplamını ekrana yazdırır.
        print("5'in katlarının toplamı:", besin_kati_toplam) #5'in katları toplamını yazdırır.
        print(n, "! =", faktoriyel) #faktöriyel sonucunu ekrana yazdırır.
        print("Fibonacci (",n,") =", fib_n) #n. Fibonacci sayısını yazdırır.
        if n >= 2: #altın oran için n en az 2 mi diye kontrol eder.
            print("Altın oran:", altin_oran) #altın oranı ekrana yazdırır.
        else: #n 2'den küçükse altın oran hesaplanamaz.
            print("Altın oran için 2'den daha büyük bir sayı gerekli.") #bilgi mesajı.
            
    devam = input("Yeni sayı için e, çıkmak için h girin: ") #devam sorusu sorar evet/hayır.
    if devam == "h": # Kullanıcı h girdiyse döngü tekrarlanmaz.
        break #öngüyü bitirir.
