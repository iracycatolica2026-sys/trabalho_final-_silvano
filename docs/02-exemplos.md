# Módulo 2: Guia de Execução e Simulação

Para rodar a simulação de ciclo de vida dos produtos (`Notebook` e `TV`), execute na raiz do repositório:

```bash
python observer_produtos.py
```

## O que o programa executa
1. Instancia dois produtos (`Notebook` e `TV`) e os observadores de cada setor.
2. Percorre todas as etapas de status desde `Reservado` até `Recebido`, exibindo as reações independentes de cada observador no console.
3. Demonstra a remoção dinâmica de um observador em tempo de execução via `remover_observador()`.