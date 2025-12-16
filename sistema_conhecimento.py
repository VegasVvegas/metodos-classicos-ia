"""
sistema_conhecimento.py
Exemplo de sistema de conhecimento com regras simples e encadeamento para frente (forward chaining).

Regras são tuplas: (premissas_set, conclusao)
Fatos são strings.
"""
from collections import deque

class KnowledgeBase:
    def __init__(self, facts=None, rules=None):
        self.facts = set(facts or [])
        self.rules = rules or []

    def infer(self):
        # forward chaining simples: aplica regras até saturação
        added = True
        applied = []
        while added:
            added = False
            for idx, (premises, conclusion) in enumerate(self.rules):
                if conclusion in self.facts:
                    continue
                if set(premises).issubset(self.facts):
                    self.facts.add(conclusion)
                    applied.append((idx, conclusion))
                    added = True
        return applied

if __name__ == '__main__':
    # Exemplo: diagnóstico simples de problema de PC
    facts = ['ligado', 'ventoinha_ruidosa', 'sem_video']
    rules = [
        (['ligado','ventoinha_ruidosa'], 'superaquecimento'),
        (['ligado','sem_video'], 'placa_mae_falha'),
        (['superaquecimento'], 'verificar_ventoinha'),
        (['placa_mae_falha'], 'verificar_placa_mae'),
        (['verificar_ventoinha','verificar_placa_mae'], 'levar_assistencia')
    ]
    kb = KnowledgeBase(facts, rules)
    applied = kb.infer()
    print("Fatos finais:", kb.facts)
    print("Regras aplicadas (ordem):", applied)
