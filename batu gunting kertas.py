import random
pilihan = ["batu",	"gunting", 	"kertas"]
print("=" * 32)
print ("        S      U      I       T     ")
print ("           K Y N N N N         ")
print("=" * 32)
print ("| Gunting | Batu | Kertas |")

rematch = "y"

while rematch == "y":

		for ronde in range(1, 5):
			print(f"\n[    RONDE  {ronde}    ]")
			print("–" * 28)
			komputer = random.choice(pilihan)
			pemain = input("Kamu            :").lower ( )
			print(f"Komputer     :{komputer}")
			if pemain == komputer :
				print("\n>>> HASIL : SERI <<<")
			elif (
				(pemain == "batu" and komputer == "gunting") or
				(pemain == "gunting" and komputer == "kertas") or
				(pemain == "kertas" and komputer == "batu")
):
				print(">>> HASIL : MENANG <<<")
			else: 
				print(">>> HASIL : KALAH <<<")
		print("\nGame Selesai")
		print("-" * 28)
		rematch = input("rematch? (y/n): ").lower( )
			
print("makasih udah main!")