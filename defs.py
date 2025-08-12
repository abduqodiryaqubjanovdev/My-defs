from getpass import getpass as safe
from time import sleep as wait
from time import localtime as time

#Hafsiz input qilish
def safe_input(x):
    return safe(x)

def localtime():
    return f"{time.tm_hour}:{time.tm_min}:{time.tm_sec}"

def int_input():
    a = input("Son kiriting: ")
    while True:
        try:
            a = int(a)
            return a
        except ValueError:
            a = input("Iltimos son kiriting: ")

def kabisa(a):
    """
    Kabisa yili ekanligini tekshirish
    Args:
        a: tekshiriladigan yil (int yoki string)
    Returns:
        None (natijani print qiladi)
    """
    try:
        # Sonni int ga o'tkazish
        year = int(a)
        
        # Kabisa yili qoidasi:
        # 1. 400 ga bo'linsa kabisa yili
        # 2. 100 ga bo'linmasa va 4 ga bo'linsa kabisa yili
        if year % 400 == 0:
            print("Kabisa yili")
        elif year % 100 == 0:
            print("Kabisa yili emas")
        elif year % 4 == 0:
            print("Kabisa yili")
        else:
            print("Kabisa yili emas")
            
    except ValueError:
        print("Xato: Iltimos to'g'ri yil kiriting")
    except Exception as e:
        print(f"Xato yuz berdi: {e}")

class Talaba:
    def __init__(self,ism,yosh):
        self.ism = ism
        self.yosh = yosh
    
    def salom_ber(self):
        return f"Salom, mening ismim {self.ism},yoshim {self.yosh}"

class Doira:
    def __init__(self,r):
        self.r = r
    def yuzasi(self):
        self.yuza = 3.14 * self.r * self.r
    def diametr(self):
        return self.yuza

class BankHisobi:
    def __init__(self,balans):
        self.balans = balans
    
    def depozit(self,depozit):
        self.balans += depozit
    def chiqar(self,amount):
        if self.balans >= amount:
            self.balans -= amount
            print(f"{amount} yechib olindi.Sizning balansingiz {self.balans}")
        else:
            print(f"")
    def get_balans(self):
        print(f"Sizning balansingiz {self.balans}")

class Avtomobil:
    def __init__(self,model,yil):
        self.model = model
        self.yil = yil
        self.yurgan_km = 0
    def yurgan_qosh(self,km):
        self.yurgan_km += km
    def malumot(self):
        return f"Model: {self.model}, Yil: {self.yil}, Yurgan km: {self.yurgan_km}"

person = {
    "Name": "john",
    "Age" : 24,
    "Country":"Norwar"
}