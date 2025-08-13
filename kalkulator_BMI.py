#KALKULATOR BMI PYTHON
print("="*50)
print("Kalkulator BMI")
print("="*50)

berat_badan = input("masukan berat badan anda: ")
tinggi_badan = input("masukan tinggi badan anda: ")
berat_badan = float(berat_badan)
tinggi_badan = float(tinggi_badan)

print(berat_badan)
print(tinggi_badan)

bmi = berat_badan/(tinggi_badan**2)

berat_badan_ideal = dict()
berat_badan_ideal['bawah'] = 18.5*(tinggi_badan**2)
berat_badan_ideal['atas'] = 25*(tinggi_badan**2)

print(f"berat badan anda adalah {bmi:.2f} kg/m^2")
print("Nilai BMI normal adalah 18.5 kg/m^2 - 25 kg/m^2")
print(f"berat badan ideal anda {berat_badan_ideal['bawah']:.2f} - {berat_badan_ideal['atas']:.2f}")

print("terima kasih sudah menggunakan program ini")