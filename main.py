class Sayohatchi:
    def __init__(self, ism):
        self.ism = ism
        self.manzillar = []
    
    def manzil_qosh(self, manzil):
        self.manzillar.append(manzil)
        print(f"🗺️  {manzil} manzili qo‘shildi.")
    
    def sayohatlar_soni(self):
        soni = len(self.manzillar)
        print(f"✈️  {self.ism} jami {soni} ta manzilda bo‘lgan.")
        return soni

# Test
s = Sayohatchi("Madina")
s.manzil_qosh("Dubay")
s.manzil_qosh("Istanbul")
s.manzil_qosh("Toshkent")
s.sayohatlar_soni()
