NODES = {
	
	"On Girisi": (100, 100),
	"Arka Giris": (700, 80),
	"Merdiven": (200, 200),
	"UBF": (320, 180),
	"KAYUZEM": (430, 150),
	"Konferans Salonu": (560, 180),
	"Sosyal Bilimler": (600, 300),
	"Fontaine": (480, 320),
	"Rektorluk": (380, 360),
	"Kantin": (240, 320),
	"Spor Salonu": (120, 300),
	"Basket": (80, 420),
	"Tenis": (200, 460),
	"Teknik Bilimler": (520, 480),
	"Otopark 1": (720, 360),
	"Otopark 2": (720, 520),
	"Muhendislik": (300, 480),
	"Intersection A": (360, 240),
	"Intersection B": (560, 420),
}


GRAPH = {
	"On Girisi": [("Merdiven", 60), ("UBF", 130)],
	"Arka Giris": [("Konferans Salonu", 40), ("Otopark 1", 90)],
	"Merdiven": [("On Girisi", 60), ("UBF", 50), ("Kantin", 120)],
	"UBF": [("Merdiven", 50), ("KAYUZEM", 70), ("Intersection A", 40)],
	"KAYUZEM": [("UBF", 70), ("Konferans Salonu", 90)],
	"Konferans Salonu": [("KAYUZEM", 90), ("Sosyal Bilimler", 110), ("Arka Giris", 40)],
	"Sosyal Bilimler": [("Konferans Salonu", 110), ("Fontaine", 60), ("Rektorluk", 80)],
	"Fontaine": [("Sosyal Bilimler", 60), ("Rektorluk", 70), ("Intersection B", 90)],
	"Rektorluk": [("Fontaine", 70), ("Kantin", 60), ("Intersection B", 100)],
	"Kantin": [("Merdiven", 120), ("Rektorluk", 60), ("Spor Salonu", 90)],
	"Spor Salonu": [("Kantin", 90), ("Basket", 80)],
	"Basket": [("Spor Salonu", 80), ("Tenis", 120)],
	"Tenis": [("Basket", 120), ("Muhendislik", 150)],
	"Teknik Bilimler": [("Intersection B", 110), ("Otopark 2", 100)],
	"Otopark 1": [("Arka Giris", 90), ("Otopark 2", 140)],
	"Otopark 2": [("Otopark 1", 140), ("Teknik Bilimler", 100)],
	"Muhendislik": [("Tenis", 150), ("Intersection A", 130)],
	"Intersection A": [("UBF", 40), ("Muhendislik", 130), ("Rektorluk", 140)],
	"Intersection B": [("Fontaine", 90), ("Rektorluk", 100), ("Teknik Bilimler", 110)],
}


def get_nodes():
	return list(NODES.keys())


def get_coords():
	return NODES.copy()


def get_graph():
	return {k: list(v) for k, v in GRAPH.items()}


def neighbors(node):
	return GRAPH.get(node, [])


if __name__ == "__main__":
	print("Nodes:", get_nodes())
