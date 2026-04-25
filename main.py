print("merhaba hava durumu uygulamasına hoşgeldiniz")
hava = input("hangi mevsimde olduğunuzu belirtiniz:")
hava=hava.lower()
if hava=="kış":
    print("hava karlı")
elif hava=="yaz":
    print("hava güneşli")
elif hava=="sonbahar":
    print("hava rüzgarlı")
elif hava=="ilkbahar":
    print("hava yağmurlu")
else:
    print("lütfen bir mevsim giriniz")
