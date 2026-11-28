catalogo = [
    {
        "titulo": "God of War",
        "precoDiaria": 15.00,
        "ativo": True
    },
    {
        "titulo": "FIFA 26",
        "precoDiaria": 18.50,
        "ativo": False
    }
]

for jogo in catalogo:
    if jogo["ativo"]:
        print(f"Jogo disponível: {jogo['titulo']} - Preço por diária: R${jogo['precoDiaria']:.2f}")