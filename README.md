# Projeto: Entidade Category com Eventos e Serialização

## Descrição
Este projeto implementa e evolui a entidade de domínio **`Category`**, adicionando funcionalidades essenciais para aplicações reais, incluindo:

- Criação e validação de categorias.
- Ativação e desativação.
- Atualização de atributos.
- **Serialização** para exportar e reconstruir objetos.
- **Eventos de domínio** para rastrear ações importantes.

O projeto segue conceitos de **Domain-Driven Design (DDD)**, priorizando comportamentos de negócio dentro da própria entidade.

## Funcionalidades

1. **Criação de Categoria**
   - Instancia uma categoria com `name`, `description` e `is_active`.
   - Valida o nome.
   - Gera evento `CategoryCreated`.

2. **Atualização de Categoria**
   - Permite atualizar `name` e `description`.
   - Gera evento `CategoryUpdated`.

3. **Ativação / Desativação**
   - Métodos para ativar (`activate`) ou desativar (`deactivate`) a categoria.
   - Gera eventos `CategoryActivated` ou `CategoryDeactivated`.

4. **Serialização**
   - Método `to_dict()` para converter a entidade em dicionário.
   - Método `from_dict()` para reconstruir a entidade a partir de dados serializados.

5. **Eventos de Domínio**
   - Cada ação relevante (criação, atualização, ativação/desativação) dispara um evento.
   - Facilita rastreamento e integração com outros sistemas.

## Estrutura do Projeto

project/
│
├─ main.py # Arquivo principal para testes
├─ category.py # Definição da entidade Category
├─ events.py # Eventos de domínio (CategoryCreated, etc.)
└─ README.md # Este arquivo

## Testes

No `main.py`, é possível testar o fluxo:

```python
from category import Category

# Criação
cat = Category(name="Eletrônicos", description="Produtos eletrônicos em geral")
print("Criado:", cat.name, cat.description, cat.is_active)
print("Eventos gerados:", cat.events)

# Serialização
cat_dict = cat.to_dict()
print("Serializado (to_dict):", cat_dict)

# Reconstrução
cat_from_dict = Category.from_dict(cat_dict)
print("Reconstruído:", cat_from_dict.name, cat_from_dict.description, cat_from_dict.is_active)