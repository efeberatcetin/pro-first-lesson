None
    
meme_dict = {
            "CRINGE": "Garip ya da utandırıcı bir şey",
            "LOL": "Komik bir şeye verilen cevap",
            "SHEESH":"onaylamamak",
            "CREEPY":"korkunç",
            "AGGRO":"agresifleşmek"
            }

print("modern kelimeler uygulamasına hoşgeldin")
for i in range(5):
    word = input("anlamadıığınız bir kelime yazınız:")
    word==word.upper()

if word in meme_dict.keys():
    print("anlamı:",meme_dict[word])
    print("bu kelimeyi henüz bilmiyorum. sözlüğe eklemem gerek.")
