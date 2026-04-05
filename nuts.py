import time
import sys
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

print("🎵 NUTS - Lil Peep feat. Rainy Bear 🎵\n")
input()
clear()

waktu_mulai = time.time()

lirik = [
    (8.04, "I can see it in your eyes that you wanna get out"),
    (12.01, "I can see it in your eyes that you need it right now"),
    (15.75, "That you need it right now"),
    (17.78, "That you wanna get out"),
    (19.83, "That you need it right now"),
    (21.76, "That you wanna get out"),
    (23.55, "Yeah, I just wanna hear the sound"),
    (25.59, "Drive our Camaros out of town"),
    (27.32, "Baby, we could leave right now, woah"),
    (30.76, "Yeah, I just wanna feel alive"),
    (33.68, "Baby, take your time"),
    (35.55, "Smokin' on this loud, woah"),
    (38.00, "---"),
    (39.06, "Girl, you know you make my cold heart warm with a touch"),
    (42.80, "One kiss, then we fuckin', I just can't get enough"),
    (46.97, "Put it on me, that's the best part, baby, the trust"),
    (50.73, "Trust me, I got nothin' for you other than love"),
    (54.50, "I remember eatin' pussy on the back of the bus"),
    (58.27, "I remember gettin' nooky 'til the sun came up"),
    (62.35, "All the places that you took me, no one came with us"),
    (66.22, "Same hoes overlook me, now they on my nuts"),
    (69.49, "🎤 nuts... 🎤")
]

for waktu_lirik, baris in lirik:
    # Anti-delay sistem: tunggu sampai detik persis lirik aslinya (anti meleset)
    while True:
        now = time.time()
        if now - waktu_mulai >= waktu_lirik:
            break
        time.sleep(0.005) # Sleep sangat lambat biar ngga berat kompinya
        
    # Kasih jarak enter pas transisi penyanyi
    if baris == "---":
        print("\n") 
        continue
        
    # Format agar di tengah
    teks_tengah = baris.center(65)
    
    # Kita naikin dikit jadi 0.012 biar typing text ga ngadet pas nyanyi
    waktu_per_huruf = 0.012 
    
    print(" " * 8, end="")
    for huruf in teks_tengah:
        sys.stdout.write(huruf)
        sys.stdout.flush()
        # Biar eksekusi tidak tertahan, delay sedikit saja
        if huruf != " ":
            time.sleep(waktu_per_huruf)
        else:
            time.sleep(0.002)
            
    print()

while time.time() - waktu_mulai < 72.0:
    time.sleep(0.1)

print("\n" + "="*75)
print("Terima kasih telah mendengarkan 'nuts' by Lil Peep ❤️".center(75))
print("="*75)