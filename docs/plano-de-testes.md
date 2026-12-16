# Plano de Testes — Kit de QA Pré-Lançamento

> **Como usar este modelo:** os campos marcados com `[ADAPTAR]` devem ser
> ajustados para cada cliente/projeto. O restante já vem preenchido com um
> exemplo fictício realista — uma plataforma de cursos online chamada
> **EducaPlay** (empresa, produto e dados 100% fictícios) — para mostrar
> exatamente como o documento entregue ao cliente fica.

| Campo | Valor |
|---|---|
| Cliente | `[ADAPTAR]` EducaPlay Cursos Online (fictício) |
| Projeto | `[ADAPTAR]` Lançamento da plataforma web de cursos (v1.0) |
| Responsável pelos testes | Isaac Furtado de Paula — QA / Automação de Testes |
| Versão do plano | 1.0 |
| Data | `[ADAPTAR]` 10/12/2026 |
| Ambiente testado | `[ADAPTAR]` Staging — `https://staging.educaplay.example` |

---

## 1. Objetivo

Validar, antes do lançamento público, que os fluxos essenciais da plataforma
de cursos funcionam de ponta a ponta para um aluno real: descobrir um curso,
criar conta, pagar, assistir às aulas e emitir o certificado. O objetivo é
lançar com risco conhecido e controlado — sem surpresas de pagamento, login ou
perda de progresso nos primeiros dias.

## 2. Escopo

Será testado:

- **Autenticação:** cadastro, login, logout, recuperação de senha, sessões.
- **Catálogo:** listagem, busca, filtros por categoria/nível, página do curso.
- **Compra:** carrinho, checkout, pagamento via Pix e cartão (ambiente de
  testes do gateway), cupom de desconto, confirmação e liberação do curso.
- **Área do aluno:** "Meus cursos", player de vídeo, progresso das aulas,
  materiais complementares, certificado em PDF.
- **Perfil:** dados pessoais, foto, troca de senha e e-mail.
- **Notificações:** e-mails transacionais (boas-vindas, compra confirmada,
  recuperação de senha, certificado disponível).
- **Responsividade:** celular, tablet e desktop nos fluxos acima.
- **Regras de negócio:** acesso somente após pagamento, expiração de acesso
  `[ADAPTAR: 12 meses]`, reembolso em até 7 dias `[ADAPTAR]`.

## 3. Fora de escopo

Não será testado nesta rodada (pode ser contratado à parte):

- Painel administrativo interno e relatórios financeiros.
- Aplicativo mobile nativo (iOS/Android) — apenas o site responsivo.
- Teste de carga/performance com muitos usuários simultâneos.
- Pentest (teste de invasão) e auditoria de segurança completa.
- Integrações com ferramentas de marketing (pixel, automação de e-mails de
  campanha) além da conferência de instalação.
- Correção dos bugs encontrados — o serviço entrega o registro, a evidência e
  o reteste após a correção pela equipe do cliente.

## 4. Estratégia de testes

1. **Leitura e levantamento:** entender o produto, os fluxos e as regras com o
   cliente; montar o checklist de cenários a partir do modelo do kit.
2. **Testes funcionais manuais:** executar o checklist por módulo, registrando
   cada bug na planilha com steps, esperado × obtido e evidência.
3. **Testes exploratórios:** sessões livres nos fluxos críticos (checkout,
   login, player) procurando edge cases: cliques repetidos, múltiplas abas,
   queda de conexão, voltar/avançar do navegador, dados inválidos.
4. **Testes negativos:** entradas inválidas, campos vazios, formatos errados,
   ações sem permissão, links expirados.
5. **Smoke automatizado (opcional):** automação dos fluxos críticos
   (login → compra → acesso ao curso) com Playwright/Cypress e testes de API
   com Postman, para rodar a cada nova versão.
6. **Reteste e regressão:** após as correções, retestar cada bug e rodar a
   regressão dos fluxos principais antes do parecer final.

## 5. Tipos de teste

| Tipo | O que cobre neste projeto |
|---|---|
| Funcional | Fluxos e regras de negócio conforme o escopo |
| Exploratório | Edge cases e comportamentos não previstos |
| Negativo | Entradas inválidas e ações indevidas |
| Regressão | Garantir que correções não quebraram o que funcionava |
| Responsividade | Layout e uso em celular, tablet e desktop |
| Compatibilidade | Navegadores e sistemas listados na seção 7 |
| Acessibilidade básica | Contraste, foco visível, textos alternativos, navegação por teclado |
| Performance percebida | Tempo de carregamento das páginas principais e do player |
| Segurança básica | Senha fraca, sessão expirada, acesso a URL protegida sem login, dados de outro usuário |
| API (quando aplicável) | Endpoints críticos com Postman: status, payload e regras |

## 6. Ambientes

| Ambiente | Uso | Observações |
|---|---|---|
| Staging `[ADAPTAR: URL]` | Testes principais | Deve espelhar produção; gateway de pagamento em modo sandbox |
| Produção | Smoke final pós-lançamento (opcional) | Apenas leitura e um fluxo de compra controlado `[ADAPTAR]` |

Pré-requisitos do ambiente: dados de exemplo (cursos publicados, cupom ativo),
gateway em sandbox com cartões/Pix de teste, e-mails transacionais ativos.

## 7. Dispositivos e navegadores

| Plataforma | Navegador / aparelho |
|---|---|
| Windows 11 | Chrome, Edge, Firefox (versões atuais) |
| Android 14 | Chrome — aparelho intermediário (ex.: Moto G) |
| iOS `[ADAPTAR]` | Safari — iPhone |
| Resoluções | 360×640 (celular), 768×1024 (tablet), 1366×768 e 1920×1080 (desktop) |

## 8. Critérios de entrada

Os testes começam quando:

- [ ] Ambiente de staging acessível e estável.
- [ ] Usuários de teste criados (aluno, aluno com curso comprado, admin se
      aplicável) — ver `docs/como-contratar.md`.
- [ ] Fluxos do escopo implementados (mesmo que com bugs).
- [ ] Gateway de pagamento em sandbox funcionando.
- [ ] Canal de comunicação definido para dúvidas e correções.

## 9. Critérios de saída (parecer de lançamento)

- **Apto para lançar:** nenhum bug crítico ou alto em aberto; bugs médios com
  contorno conhecido e aceitos pelo cliente.
- **Apto com ressalvas:** nenhum bug crítico; bugs altos com plano de correção
  e risco aceito por escrito pelo cliente.
- **Não apto:** existe bug crítico em aberto (pagamento, login, perda de
  dados/acesso) ou fluxo essencial quebrado sem contorno.

Além disso: 100% dos cenários do checklist executados (ou justificativa para
os não executados) e reteste de todos os bugs corrigidos dentro do prazo.

## 10. Riscos

| Risco | Impacto | Mitigação |
|---|---|---|
| Ambiente de staging diferente de produção | Bug só aparece no lançamento | Conferir variáveis, gateway e e-mails; smoke em produção |
| Correções chegando no fim do prazo | Sem tempo de reteste/regressão | Entregas parciais da planilha a cada rodada; priorizar críticos |
| Gateway sandbox ≠ comportamento real | Pix/cartão falhando para cliente real | Testar confirmação, expiração e erro; validar 1 compra real controlada `[ADAPTAR]` |
| Escopo crescer durante os testes | Atraso e cobertura diluída | Congelar escopo neste plano; novos pedidos viram rodada extra |

## 11. Cronograma (exemplo — `[ADAPTAR]`)

| Dia | Atividade | Entrega |
|---|---|---|
| 1 | Levantamento, plano e checklist adaptados | Plano de testes |
| 2–4 | Execução dos testes por módulo | Planilha de bugs (parcial diária) |
| 5 | Exploratório nos fluxos críticos + responsividade | Planilha atualizada |
| 6–7 | Reteste das correções + regressão | Status atualizados |
| 8 | Relatório final com parecer de lançamento | Relatório final |

Prazos típicos do serviço: **5 a 10 dias**, conforme tamanho da plataforma.

## 12. Entregáveis

1. Este plano de testes adaptado ao projeto.
2. Checklist de cenários executado (100+ itens).
3. Planilha de bugs com severidade, prioridade, status, evidências e
   dashboard automático.
4. Rodada de reteste e regressão após as correções.
5. Relatório final com métricas, riscos restantes e parecer de lançamento.
6. (Opcional) Smoke automatizado dos fluxos críticos.

## 13. Comunicação

- Atualização diária do andamento e dos bugs críticos encontrados.
- Bug crítico é avisado na hora, sem esperar o relatório.
- Dúvidas de regra de negócio são registradas e respondidas pelo cliente;
  enquanto não há resposta, o cenário fica marcado como bloqueado no checklist.
