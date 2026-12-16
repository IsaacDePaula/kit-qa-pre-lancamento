# Kit de QA Pré-Lançamento

![QA](https://img.shields.io/badge/QA-Pr%C3%A9--Lan%C3%A7amento-1F3864)
![Checklist](https://img.shields.io/badge/Checklist-130%20cen%C3%A1rios-2E7D32)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Planilha-Excel-217346?logo=microsoftexcel&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

**Vai lançar um site, app ou plataforma?** Este kit é o pacote completo de
testes que eu entrego antes do lançamento: plano de testes, checklist de
**130 cenários**, planilha de bugs profissional com evidências, reteste das
correções, regressão e relatório final com **parecer de lançamento**
(apto / apto com ressalvas / não apto).

Aqui você vê exatamente o que recebe ao contratar — todos os documentos estão
preenchidos com um exemplo fictício realista (plataforma de cursos online
"EducaPlay") para você avaliar o formato antes de fechar.

## Autor

**Isaac Furtado de Paula** — QA / Automação de Testes
(Python, Playwright, Selenium, Cypress, pytest, APIs/Postman)

- 99Freelas: https://www.99freelas.com.br/user/IsaacFlipperArts
  — **10 projetos concluídos, avaliação 4,92/5**, a maioria testando
  plataformas reais
- LinkedIn: https://www.linkedin.com/in/isaac-de-paula-4358ba388
- GitHub: https://github.com/IsaacDePaula

## Para quem serve

- Quem vai **lançar** um site, loja, plataforma, SaaS ou app e não quer
  descobrir os bugs pelos primeiros clientes.
- Quem **contratou um dev/agência** e quer uma validação independente antes
  de pagar a entrega final.
- Quem já lançou e quer uma **rodada de qualidade** nos fluxos que dão
  dinheiro: cadastro, login, checkout/pagamento e área do cliente.

## O que o kit contém

| Entregável | Arquivo | O que é |
|---|---|---|
| Plano de testes | [`docs/plano-de-testes.md`](docs/plano-de-testes.md) | Escopo, estratégia, ambientes, dispositivos, critérios de entrada/saída, riscos e cronograma — preenchido com exemplo e campos `[ADAPTAR]` |
| Checklist de cenários | [`docs/checklist-cenarios.md`](docs/checklist-cenarios.md) | **130 itens** em 13 áreas: autenticação, cadastro, navegação, formulários, busca/filtros, carrinho/checkout/pagamento, perfil, notificações, mobile/responsivo, performance, acessibilidade, segurança básica e SEO/conteúdo |
| Planilha de bugs | [`templates/planilha-de-bugs.xlsx`](templates/planilha-de-bugs.xlsx) | Excel com abas Bugs, Dashboard (contagens automáticas) e Instruções; listas suspensas, formatação condicional, filtros e 8 bugs de exemplo no formato cenário → steps → esperado × obtido |
| Regressão e reteste | [`docs/roteiro-regressao-reteste.md`](docs/roteiro-regressao-reteste.md) | Smoke test, regressão direcionada/completa, matriz de cobertura e critérios de aprovação de versão |
| Relatório final | [`docs/relatorio-final-exemplo.md`](docs/relatorio-final-exemplo.md) | Exemplo completo: parecer de lançamento, resumo executivo, métricas, bugs por severidade, riscos restantes e recomendações |
| Templates | [`templates/`](templates/) | Reporte de bug, caso de teste e evidência (print/vídeo/log) reutilizáveis |
| Gerador da planilha | [`gerar_planilha.py`](gerar_planilha.py) | Script Python que gera a planilha de bugs para cada novo cliente/projeto |
| Como contratar | [`docs/como-contratar.md`](docs/como-contratar.md) | Etapas, prazos típicos (5–10 dias), o que você recebe e o que precisa fornecer |

## Como o serviço funciona

1. **Conversa inicial** — você mostra o produto e os fluxos críticos.
2. **Plano + checklist adaptados** ao seu escopo, para sua aprovação.
3. **Execução dos testes** por módulo, com bugs registrados e evidências;
   bug crítico é avisado na hora.
4. **Sua equipe corrige** na ordem de severidade/prioridade da planilha.
5. **Reteste + regressão** — confirmo cada correção e revalido os fluxos
   principais.
6. **Relatório final** com parecer: lançar, lançar com ressalvas ou segurar —
   e o porquê, com números.

Detalhes, prazos e o que você precisa fornecer (acesso ao ambiente, usuários
de teste, pagamento em sandbox): [`docs/como-contratar.md`](docs/como-contratar.md).

## Gerando a planilha de bugs para um novo projeto

```bash
pip install -r requirements.txt

# Com os bugs fictícios de exemplo (demonstração)
python gerar_planilha.py

# Para um cliente real, vazia e personalizada
python gerar_planilha.py --cliente "Empresa X" --projeto "App Y" \
    --sem-exemplos --saida planilha-empresa-x.xlsx
```

Testes do gerador:

```bash
python -m pytest tests/ -v
```

## Estrutura do repositório

```
kit-qa-pre-lancamento/
├── README.md
├── LICENSE
├── gerar_planilha.py            # gera a planilha de bugs (openpyxl)
├── requirements.txt
├── docs/
│   ├── plano-de-testes.md
│   ├── checklist-cenarios.md    # 130 cenários em 13 áreas
│   ├── roteiro-regressao-reteste.md
│   ├── relatorio-final-exemplo.md
│   └── como-contratar.md
├── templates/
│   ├── planilha-de-bugs.xlsx    # Bugs + Dashboard + Instruções
│   ├── template-reporte-de-bug.md
│   ├── template-caso-de-teste.md
│   └── template-evidencia.md
└── tests/
    └── test_gerar_planilha.py
```

> Todos os nomes, empresas, datas e números dos exemplos são **fictícios** e
> servem apenas para demonstrar o formato das entregas.

## English summary

Pre-launch QA kit by **Isaac Furtado de Paula** (QA / test automation:
Python, Playwright, Selenium, Cypress, pytest, Postman; 10 projects and
4.92/5 on 99Freelas). A productized deliverable package for clients launching
a website, app or platform: test plan, 130-scenario checklist across 13
areas, professional Excel bug tracker (auto dashboard, dropdowns, conditional
formatting) generated by a Python script, regression/retest playbook, and a
final report with a go / go-with-caveats / no-go launch verdict. All example
data is fictional. Documents are in Portuguese, aimed at Brazilian clients.
