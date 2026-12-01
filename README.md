# Sistema de Acompanhamento de Status de Produtos (Design Pattern Observer)

## Objetivo
Demonstrar na prática a aplicação do padrão de projeto comportamental **Observer** em Python, desacoplando o gerenciamento de status de um produto das notificações enviadas aos setores de Estoque, Financeiro, Cliente, Logística e Segurança.

## Público-alvo
Estudantes de Engenharia de Software, Inteligência Artificial e desenvolvedores iniciantes interessados em Programação Orientada a Objetos (POO) e Padrões de Projeto.

## Pré-requisitos
- Python 3.8 ou superior instalado
- Conhecimentos básicos de classes, herança e polimorfismo em Python

## Estrutura do Projeto
- `observer_produtos.py`: Implementação completa do padrão Observer com a classe `Produto` (Subject) e os observadores (`Estoque`, `Financeiro`, `Cliente`, `Logistica` e `Seguranca`).
- `docs/01-introducao.md`: Conceitos fundamentais do Design Pattern Observer e sua arquitetura no projeto.
- `docs/02-exemplos.md`: Guia de execução e fluxo de estados simulados no código.
- `conflito-resolvido.md`: Registro técnico da resolução de conflito de merge.
- `aprendizados.md`: Reflexão final sobre o fluxo de trabalho com Git e GitHub.

## Como navegar
1. Leia a arquitetura do padrão em `docs/01-introducao.md`.
2. Consulte o guia de execução em `docs/02-exemplos.md`.
3. Execute o programa no terminal com `python observer_produtos.py`.

## Autoria
Desenvolvido para o Projeto Final Integrador de Git e GitHub.