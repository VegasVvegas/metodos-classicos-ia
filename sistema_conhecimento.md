# Projeto 6 — Banco de Conhecimentos (Sistema Especialista)
**Objetivo:** Criar um sistema especialista simples com encadeamento para frente (forward chaining).

## Arquivo principal
`sistema_conhecimento.py`

## Descrição do problema
Regras: premissas -> conclusão; fatos iniciais; o motor aplica regras até saturação.

## Exemplo de uso
```bash
python sistema_conhecimento.py
```

## Imagem ilustrativa
![kb_diagram](images/kb_diagram.png)

## Observações
Limitações: não trata prioridades, inconsistências ou contradições. Melhorias: adicionar backward chaining, sistema baseado em confiança/certeza.
