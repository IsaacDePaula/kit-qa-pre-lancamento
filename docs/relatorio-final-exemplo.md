# Relatório Final de Testes — Exemplo

> Exemplo fictício de relatório entregue ao cliente (plataforma de cursos
> **EducaPlay**, dados inventados) para mostrar o formato, as métricas e o
> parecer de lançamento do Kit de QA Pré-Lançamento.

| Campo | Valor |
|---|---|
| Cliente / projeto | EducaPlay Cursos Online (fictício) — lançamento v1.0 |
| Período de testes | 10 a 17/12/2026 (fictício) |
| Ambiente | Staging (espelho de produção), gateway em sandbox |
| Responsável | Isaac Furtado de Paula — QA / Automação de Testes |
| Documentos relacionados | Plano de testes, checklist de cenários, planilha de bugs |

## Parecer de lançamento

### 🟡 APTO COM RESSALVAS

A plataforma pode lançar na data planejada **desde que** o bug alto BUG-007
(link de recuperação de senha expirando em menos de 1 minuto) seja corrigido
e retestado antes da abertura ao público, ou o cliente aceite por escrito o
risco de usuários travados na recuperação de senha na primeira semana.

Não há bug crítico em aberto: o único crítico encontrado (BUG-001, Pix
aprovado não liberava o curso) foi corrigido e aprovado no reteste. Os bugs
médios e baixos restantes têm contorno ou impacto apenas visual e podem
entrar na primeira atualização pós-lançamento.

> Escala do parecer: 🟢 **Apto** (nenhum crítico/alto em aberto) ·
> 🟡 **Apto com ressalvas** (sem crítico; alto com plano/risco aceito) ·
> 🔴 **Não apto** (crítico em aberto ou fluxo essencial quebrado).

## Resumo executivo

Foram executados 126 dos 130 cenários do checklist (4 não se aplicam a esta
versão). Encontramos **14 bugs**: 1 crítico, 4 altos, 5 médios e 4 baixos.
Após duas rodadas de correção e reteste, **11 foram aprovados/fechados**,
restando 3 em aberto (1 alto, 1 médio, 1 baixo), nenhum deles bloqueando
compra, login ou acesso ao conteúdo.

Os fluxos que geram receita — descoberta do curso, cadastro, checkout com
Pix e cartão, liberação do acesso e player — estão funcionando de ponta a
ponta em desktop e celular. Os principais riscos restantes estão em
recuperação de senha e em detalhes de acabamento (certificado, foto de
perfil), detalhados abaixo.

## Métricas

| Métrica | Resultado |
|---|---|
| Cenários do checklist | 130 |
| Cenários executados | 126 (97%) |
| Cenários aprovados de primeira | 108 |
| Taxa de aprovação inicial | 86% |
| Bugs registrados | 14 |
| Bugs corrigidos e retestados (aprovados) | 11 |
| Bugs em aberto | 3 |
| Rodadas de reteste/regressão | 2 |
| Dispositivos/navegadores | Chrome, Edge, Firefox (Windows); Chrome (Android); Safari (iOS) |

### Bugs por severidade

| Severidade | Encontrados | Fechados | Em aberto |
|---|---:|---:|---:|
| Crítica | 1 | 1 | 0 |
| Alta | 4 | 3 | 1 |
| Média | 5 | 4 | 1 |
| Baixa | 4 | 3 | 1 |
| **Total** | **14** | **11** | **3** |

## Bugs em aberto e riscos restantes

| ID | Severidade | Resumo | Risco se lançar assim | Recomendação |
|---|---|---|---|---|
| BUG-007 | Alta | Link de recuperação de senha expira em <1 min (e-mail promete 30 min) | Usuários travados fora da conta; suporte sobrecarregado na semana 1 | Corrigir e retestar antes do lançamento |
| BUG-004 | Média | Progresso da aula não salva ao fechar a aba (corrigido, aguardando reteste final) | Aluno perde o ponto da aula; reclamações pontuais | Retestar na próxima versão; comunicar contorno (pausar antes de sair) |
| BUG-006 | Baixa | Foto de perfil >2 MB falha sem mensagem | Frustração silenciosa no perfil | Mensagem de erro simples na primeira atualização |

> Na planilha de bugs de exemplo deste kit, 8 desses bugs estão preenchidos
> no formato completo (cenário, steps, esperado × obtido, evidência) para
> demonstrar o registro.

## O que foi testado

- **Autenticação e cadastro:** login, recuperação de senha, permissões,
  cadastro com dados válidos/inválidos, CPF, termos.
- **Catálogo, busca e filtros:** relevância, estados vazios, ordenação,
  paginação.
- **Carrinho e checkout:** Pix (QR, expiração, confirmação), cartão
  (aprovado/recusado), cupom, clique duplo, liberação do acesso.
- **Área do aluno:** player, progresso, materiais, certificado em PDF.
- **Perfil e notificações:** edição de dados, foto, e-mails transacionais.
- **Responsivo:** 360×640, 768×1024, 1366×768 e 1920×1080.
- **Acessibilidade básica e segurança básica:** contraste, teclado, foco,
  acesso sem login, troca de ID na URL, upload indevido.

## O que não foi testado (fora de escopo)

Painel administrativo, app nativo, teste de carga, pentest e integrações de
marketing além da conferência de instalação — conforme o plano de testes.
Recomenda-se uma rodada de smoke em produção logo após o lançamento e, se o
volume crescer, um teste de carga antes de campanhas grandes.

## Sugestões de melhoria (não são bugs)

1. Mostrar o prazo de acesso ("válido até DD/MM/AAAA") na página do curso em
   "Meus cursos" — hoje o aluno só descobre ao expirar.
2. Botão "continuar de onde parei" na home do aluno, reduzindo cliques até a
   aula.
3. Texto do e-mail de recuperação alinhado ao prazo real do link (ver
   BUG-007) e botão de reenvio na tela de login.
4. Página de erro 404 com busca de cursos, aproveitando o tráfego perdido.

## Recomendações finais

1. Corrigir e retestar o BUG-007 antes de abrir ao público.
2. Lançar com monitoramento de erros e do funil de checkout na primeira
   semana (quantos iniciam × concluem o pagamento).
3. Agendar a primeira atualização pós-lançamento com BUG-004, BUG-006 e as
   sugestões de UX acima.
4. Automatizar o smoke dos fluxos críticos (login → compra → acesso) para
   rodar a cada nova versão e evitar regressão silenciosa.

---

*Relatório de exemplo do Kit de QA Pré-Lançamento — Isaac Furtado de Paula.
Todos os nomes, datas e números são fictícios.*
