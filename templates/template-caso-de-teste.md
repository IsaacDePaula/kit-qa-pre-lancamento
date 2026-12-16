# Template de Caso de Teste

> Use para os cenários críticos que merecem roteiro detalhado (fluxos de
> dinheiro, login, permissões). Para o restante, o checklist de cenários
> costuma bastar. Um caso de teste = um objetivo verificável.

---

## CT-XXX — [Título: ação + resultado esperado]

| Campo | Valor |
|---|---|
| Módulo | |
| Tipo | Funcional / Negativo / Regressão / Smoke |
| Prioridade | Alta / Média / Baixa |
| Automatizado? | Sim (link do teste) / Não / Candidato |
| Pré-condições | [Usuário, dados e estado necessários antes de começar] |

### Steps

| # | Ação | Resultado esperado |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

### Dados de teste

- Usuário: `[ADAPTAR]`
- Valores/arquivos: `[ADAPTAR]`

### Critério de aprovação

[O que precisa ser verdade no fim para o caso passar. Se falhar, registrar
bug e anotar o ID aqui: BUG-___]

---

## Exemplo preenchido (fictício)

## CT-001 — Comprar curso com Pix e acessar o conteúdo

| Campo | Valor |
|---|---|
| Módulo | Checkout / Área do aluno |
| Tipo | Funcional (E2E) / Smoke |
| Prioridade | Alta |
| Automatizado? | Candidato (Playwright) |
| Pré-condições | Aluno cadastrado sem o curso; gateway em sandbox; curso publicado |

### Steps

| # | Ação | Resultado esperado |
|---|---|---|
| 1 | Logar como aluno e abrir o catálogo | Catálogo lista os cursos com preço |
| 2 | Abrir o curso "Python do Zero" e clicar em "Comprar" | Carrinho com o curso e total correto |
| 3 | Finalizar compra escolhendo Pix | QR code e código copia-e-cola exibidos |
| 4 | Confirmar o pagamento no sandbox | Tela de confirmação do pedido |
| 5 | Abrir "Meus cursos" | Curso disponível, sem precisar relogar |
| 6 | Abrir a primeira aula e dar play | Vídeo toca e o progresso começa a registrar |

### Dados de teste

- Usuário: `aluno.teste@exemplo.com`
- Pagamento: Pix sandbox do gateway

### Critério de aprovação

Pedido confirmado, curso liberado imediatamente e primeira aula reproduzindo.
Se falhar, registrar bug e anotar o ID aqui: BUG-___
