import turtle
import time
from PIL import Image
import os

# --- Resim Boyutlandırma ---
def resim_hazirla(resim_adi, g, y):
    jpg, gif = f"{resim_adi}.jpg", f"{resim_adi}.gif"
    if os.path.exists(jpg):
        img = Image.open(jpg)
        img = img.resize((g, y), Image.Resampling.LANCZOS)
        img.save(gif)
        return gif
    return "square"

# --- Sahne Kurulumu ---
pencere = turtle.Screen()
pencere.title("Otonom Hastane Lojistiği - Gelişmiş Ortam")
pencere.bgcolor("#D6EAF8") # Temel hastane mavisi
pencere.setup(width=1100, height=850)
pencere.tracer(0)

# Görseller
robot_gif = resim_hazirla("robot", 45, 45)
eczane_gif = resim_hazirla("eczane", 95, 95)
oda_gif = resim_hazirla("oda", 85, 85)
ilac_gif = resim_hazirla("ilac", 20, 20)
resep_gif = resim_hazirla("resepsiyon", 210, 160)

for g in [robot_gif, eczane_gif, oda_gif, ilac_gif, resep_gif]:
    if g != "square": pencere.addshape(g)

# --- Gerçekçi Hastane Ortamı Çizimi ---
def hastane_tasarla():
    c = turtle.Turtle()
    c.hideturtle(); c.speed(0)
    
    # 1. Genel Zemin (Odalar ve Ofisler Bölgesi)
    c.penup(); c.goto(-550, 400); c.color("#EBF5FB"); c.begin_fill()
    for _ in range(2): c.forward(1100); c.right(90); c.forward(800); c.end_fill()

    # 2. Ana Koridor (Parlak Beyaz Zemin)
    c.penup(); c.goto(-550, 75); c.color("#FFFFFF"); c.begin_fill()
    for _ in range(2): c.forward(1100); c.right(90); c.forward(150); c.right(90)
    c.end_fill()

    # 3. Duvar Kalınlıkları ve Gölgelendirme
    c.pensize(8); c.color("#2E86C1")
    c.penup(); c.goto(-550, 80); c.pendown(); c.forward(1100) # Üst Duvar
    c.penup(); c.goto(-550, -80); c.pendown(); c.forward(1100) # Alt Duvar
    
    # 4. Oda Giriş Çizgileri (Kapı Eşikleri)
    def kapi_ciz(x, y):
        c.penup(); c.goto(x-30, y); c.pensize(10); c.color("#AED6F1"); c.pendown()
        c.forward(60)

    kapi_ciz(-400, 80); kapi_ciz(350, 80); kapi_ciz(350, -80)

    # 5. Dekoratif Tıbbi Semboller (Hastane olduğunu belli eder)
    def sembol_koy(x, y):
        c.penup(); c.goto(x, y); c.color("#E74C3C")
        c.write("✚", align="center", font=("Arial", 20, "bold"))

    sembol_koy(-500, 250); sembol_koy(500, 250); sembol_koy(-500, -250)

hastane_tasarla()

# --- Statik Birimler ve Metinler ---
def birim_koy(x, y, gif, isim, metin_ustte=True):
    b = turtle.Turtle()
    b.hideturtle(); b.penup(); b.goto(x, y)
    b.shape(gif if gif != "square" else "square")
    b.stamp()
    # Metin konumu: Oda 1 Üstte, Oda 2 Altta
    metin_y = y + 65 if metin_ustte else y - 90
    b.goto(x, metin_y)
    b.color("#1B4F72")
    b.write(isim, align="center", font=("Arial", 11, "bold"))

birim_koy(-400, 165, eczane_gif, "MERKEZ ECZANE", True)
birim_koy(0, 0, resep_gif, "ANA RESEPSİYON", False)
birim_koy(350, 235, oda_gif, "HASTA ODASI 101", True)   # Yazı Üstte
birim_koy(350, -235, oda_gif, "HASTA ODASI 102", False) # Yazı Altta

# --- Durum Paneli ---
panel = turtle.Turtle()
panel.hideturtle(); panel.penup(); panel.goto(0, -380)
def mesaj_yaz(mesaj):
    panel.clear(); panel.color("#1B4F72")
    panel.write(f"ROBOT SİSTEMİ: {mesaj}", align="center", font=("Verdana", 12, "bold"))

# --- Aktif Nesneler ---
robot = turtle.Turtle(); robot.shape(robot_gif); robot.penup(); robot.pensize(3); robot.color("#3498DB")
ilac1 = turtle.Turtle(); ilac1.shape(ilac_gif); ilac1.penup()
ilac2 = turtle.Turtle(); ilac2.shape(ilac_gif); ilac2.penup()

# Sabit Hız Ayarları
bx, by = -400, 45 
robot.goto(bx, by)
HIZ_ADIMI = 3  
BEKLEME = 0.02 

def senkron_guncelle():
    if ilac1.isvisible(): ilac1.goto(robot.xcor() - 10, robot.ycor() + 25)
    if ilac2.isvisible(): ilac2.goto(robot.xcor() + 10, robot.ycor() + 25)
    pencere.update()

# --- Sabit Hareket Motoru ---
def robot_git(hx, hy, silme=False):
    while robot.distance(hx, hy) > HIZ_ADIMI:
        if silme: robot.clear() 
        robot.setheading(robot.towards(hx, hy))
        robot.forward(HIZ_ADIMI)
        senkron_guncelle()
        time.sleep(BEKLEME)
    robot.goto(hx, hy)
    if silme: robot.clear()
    senkron_guncelle()

# --- Görev Döngüsü ---
def baslat():
    mesaj_yaz("Robot Hazır. Eczaneden ilaç yüklemesi yapılıyor...")
    time.sleep(2)
    robot.pendown()
    
    # 1. Oda 1 Teslimat
    mesaj_yaz("Oda 101'e hareket ediliyor (Resepsiyon bypass ediliyor)...")
    robot_git(-180, 45)   
    robot_git(-180, 130)  # Resepsiyonun üstünden kavis
    robot_git(350, 130)   # Oda 1 kapı hizası
    robot_git(350, 180)   # Kapı önünde duruş
    mesaj_yaz("İlaç Oda 101'e teslim edildi.")
    time.sleep(1); ilac1.hideturtle(); senkron_guncelle()
    
    # 2. Oda 2 Teslimat
    mesaj_yaz("Oda 102 için rota güncelleniyor...")
    robot_git(350, 130)   
    robot_git(350, -130)  # Koridorda aşağı iniş
    robot_git(350, -180)  # Kapı önünde duruş
    mesaj_yaz("İlaç Oda 102'ye teslim edildi.")
    time.sleep(1); ilac2.hideturtle(); senkron_guncelle()
    
    # 3. Dönüş (Tamamen Sabit Hızla)
    mesaj_yaz("Görev tamamlandı. Eczaneye dönülüyor...")
    robot.penup()
    # Dönüş rotası resepsiyonun altından
    robot_git(220, -130, silme=True) 
    robot_git(220, -220, silme=True) 
    robot_git(-180, -220, silme=True)
    robot_git(-180, 45, silme=True)
    robot_git(bx, by, silme=True)   

    robot.setheading(0)
    mesaj_yaz("Robot Eczaneye döndü. Yeni görev için beklemede.")

baslat()
pencere.mainloop()