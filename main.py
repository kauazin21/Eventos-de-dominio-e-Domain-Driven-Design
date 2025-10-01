# main.py
from domain.category import Category
import json

def main():
    print("=== Teste: criação e eventos ===")
    c = Category(name="Eletrônicos", description="Produtos eletrônicos em geral")
    print("Criado:", c)
    print("Eventos gerados após criação:", [type(e).__name__ for e in c.events])

    # Serialização
    data = c.to_dict()
    print("\nSerializado (to_dict):")
    print(json.dumps(data, ensure_ascii=False, indent=2))

    # Reconstrução
    c2 = Category.from_dict(data)
    print("\nReconstruído com from_dict:", c2)
    print("Eventos do reconstruído (esperado vazio):", [type(e).__name__ for e in c2.events])

    # Verificar equivalência via dicionário
    assert c.to_dict() == c2.to_dict(), "Erro: to_dict() e from_dict() não são equivalentes"
    print("\n✓ Serialização ⇄ Desserialização equivalentes (comparação de dicts)")

    # Atualização -> deve gerar CategoryUpdated
    print("\n=== Atualização (update) ===")
    c.update(name="Eletrônicos Modernos", description="Gadgets e acessórios")
    print("Após update:", c)
    print("Eventos acumulados:", [type(e).__name__ for e in c.events])

    # Desativar / Ativar
    print("\n=== Desativar/Ativar ===")
    c.deactivate()
    print("Após deactivate:", c)
    c.activate()
    print("Após activate:", c)
    print("Eventos finais:", [type(e).__name__ for e in c.events])

    # Coletar e limpar eventos
    collected = c.clear_events()
    print("\nEventos coletados e limpos (imprimindo objetos):")
    for e in collected:
        print(" ", e)

if __name__ == "__main__":
    main()
