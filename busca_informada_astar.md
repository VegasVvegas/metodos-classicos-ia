# Projeto 1 — Busca Informada (A*)
**Objetivo:** Implementar A* para encontrar o caminho mínimo em uma grade 2D com obstáculos.

## Arquivo principal
`busca_informada_astar.py`

## Descrição do problema
Dado um mapa em grade (0 = livre, 1 = obstáculo), encontrar um caminho ótimo entre `start` e `goal` usando heurística admissível.

## Exemplo de uso
```bash
python busca_informada_astar.py
```
Saída esperada (exemplo):
```
Caminho encontrado: [(0,0), (1,0), ..., (4,4)]
```

## Imagem ilustrativa
![astar_grid](images/astar_grid.png)

## Observações
Heurísticas suportadas: 'manhattan' e 'euclidean'. Melhorias: permitir movimentos diagonais, adicionar custo por terreno.
