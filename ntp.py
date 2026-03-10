class araba:
    def __init__(self,renk,marka,model):
        self.marka=marka
        self.renk=renk
        self.model=model
        self.calisiyormu=True
    def hareket(self):
        if not self.calisiyormu:
            self.calisiyormu=True
            print("araç çalıştırıldı")
        else:
            print("zaten çaılışıyor")
    def bilgiver(self):
        durum="Çalışıyor"  if self.calisiyormu else "Duruyor"
        print(f"Araç: {self.marka}, {self.model}, {self.renk}, Durum:{durum}")
