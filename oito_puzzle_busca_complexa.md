# Projeto 3 — Busca Complexa (8-Puzzle)
**Objetivo:** Resolver o 8-puzzle com A* (heurística Manhattan) e IDA*; comparar desempenho.

## Arquivo principal
`oito_puzzle_busca_complexa.py`

## Descrição do problema
Estado representado por tupla de 9 inteiros; meta é `(1,2,3,4,5,6,7,8,0)`.

## Exemplo de uso
```bash
python oito_puzzle_busca_complexa.py
```

## Imagem ilustrativa
![8puzzle_seq](images/8puzzle_seq.png)

## Observações
Manhattan é heurística admissível. Melhorias: implementar hashing mais eficiente, usar pattern database.
