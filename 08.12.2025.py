class prog_ierices:
    def __init__(self,cena,brends,krasa,OS):
         self.__cena=cena
         self.__brends=brends
         self.krasa=krasa
         self.OS=OS
    def izvadit_cenu_ar_pvn(self):
        cena_pvn=self.__cena*1.21
        print(f'Cena ar pvn{cena_pvn}, Brends: {self.__brend}, OS: {self.OS}')
    def izvade2(self):
        print(f'Klases nosaukums: Programmvadāmās ierīces')
class plansete(prog_ierices):
    def __init__(self,cena,brends,krasa,OS,diagonale):
        super().__init__(cena,brends,krasa,OS)
        self.diagonale=diagonale
    def izvadit_cenu_ar_pvn(self):
        cena_pvn=self.__cena*1.21
        print(f'Planšetes cena ar pvn: {cena_pvn}')
    def izvade2(self):
        print(f'Brends: {self.__brends}, Diagonāle: {self.diagonale}')
class vienkorpusa_ierices(prog_ierices):
    def __init__(self,cena,brends,krasa,OS,papild_cena:
        super().__init__(cena, brends, krasa, OS)
        self.papild_cena = papild_cena
    def izvade(self):
        print(f'Programmvadāmās ierīces brends ir {self.brends}, bet krāsa ir {self.krasa}.')

#objekti
p=plansete(300, "Samsung", "Melna", "Android", "Linux")
v=vienkorpusa_ierices(120, "Apple", "Balta", "Linux", 150)

p.izvadit_cenu_ar_pvn()
p.izvade2()

v.izvade()