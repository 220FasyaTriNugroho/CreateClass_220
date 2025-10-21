class PersegiPanjang():
    def __init__(self, panjang, lebar):
        self.panjang = panjang  # Menginisialisasi nilai panjang
        self.lebar = lebar      # Menginisialisasi nilai lebar

    def keliling(self):
        return 2 * (self.panjang + self.lebar)  
        # Menghitung dan mengembalikan keliling persegi panjang

    def luas(self):
        return self.panjang * self.lebar           
        # Menghitung dan mengembalikan luas persegi panjang

    def __str__(self):
        return f"Persegi Panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"  
        # Method untuk mencetak data persegi panjang dengan format tertentu
    

try:
    panjang_input = int(input("Masukkan panjang (cm): "))     # Input nilai panjang dari pengguna
    lebar_input = int(input("Masukkan lebar (cm): "))       # Input nilai lebar dari pengguna

    pp = PersegiPanjang(panjang_input, lebar_input)  # Membuat objek dari kelas PersegiPanjang dengan panjang dan lebar yang diberikan
    print("Keliling:", pp.keliling(), "cm")          # Menghitung dan mencetak keliling persegi panjang menggunakan method keliling()
    print("Luas:", pp.luas(), "cm^2")              # Menghitung dan mencetak luas persegi panjang menggunakan method luas()

except ValueError:
    print("Input harus berupa angka.")                   # Error handling jika input bukan merupakan angka