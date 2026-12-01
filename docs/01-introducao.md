# Módulo 1: Arquitetura do Design Pattern Observer

O padrão **Observer** define uma dependência um-para-muitos entre objetos para que, quando um objeto mude de estado, todos os seus dependentes sejam notificados automaticamente.

## Componentes no Projeto
- **Subject (`Produto`):** Mantém a lista de observadores inscritos, valida transições de status (`Em estoque`, `Reservado`, `Vendido`, `Para entrega`, `Em análise`, `Despachado`, `Recebido`) e dispara `notificar_observadores()`.
- **Observer Base (`ObservadorProduto`):** Define o contrato `atualizar(produto)` obrigatório para todas as subclasses.
- **Concrete Observers:** `Estoque`, `Financeiro`, `Cliente`, `Logistica` e `Seguranca` reagem apenas aos status relevantes para cada setor.