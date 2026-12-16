# Roteiro de Regressão e Reteste

Este roteiro define como as correções são validadas no Kit de QA
Pré-Lançamento: o que é reteste, o que é regressão, quando rodar cada um e
quais critérios aprovam uma nova versão para lançamento.

## Conceitos rápidos

| Termo | Significado |
|---|---|
| **Reteste** | Executar de novo os steps exatos de um bug corrigido para confirmar que ele sumiu. |
| **Smoke test** | Passada rápida (15–30 min) nos fluxos vitais: site abre, login funciona, fluxo principal completa. Serve para dizer "essa versão dá para testar". |
| **Regressão** | Reexecutar cenários que já passavam para garantir que a correção (ou a nova versão) não quebrou outra coisa. |
| **Regressão completa** | Checklist inteiro de novo. Reservada para mudanças grandes ou véspera de lançamento. |

## Fluxo de uma rodada de correção

1. **Cliente/equipe corrige** os bugs e publica a nova versão no ambiente de
   testes, avisando quais IDs foram corrigidos.
2. **Smoke test** na nova versão. Se um fluxo vital quebrou, a rodada para
   aqui e o problema volta como bug crítico — não adianta retestar o resto.
3. **Reteste** de cada bug corrigido, seguindo os steps originais da planilha:
   - Corrigiu → status **Reteste aprovado**, campo Reteste = Aprovado.
   - Continua quebrando (ou quebrou de outro jeito) → status
     **Reteste reprovado**, nova evidência anexada e comentário do que mudou.
4. **Regressão direcionada:** cenários do mesmo módulo do bug + fluxos que
   dependem dele. Ex.: corrigiu o checkout → regressão em carrinho, cupom,
   liberação do curso e e-mail de confirmação.
5. **Atualização da planilha e do dashboard** ao fim da rodada, com resumo
   para o cliente: quantos aprovados, quantos reprovados, o que falta.

## Smoke test — checklist mínimo (exemplo: plataforma de cursos)

- [ ] Página inicial carrega sem erro, em desktop e celular.
- [ ] Login com usuário válido funciona; logout também.
- [ ] Catálogo lista os cursos e a busca retorna resultado.
- [ ] Página de um curso abre com preço e botão de compra.
- [ ] Checkout abre e aceita um pagamento de teste (sandbox).
- [ ] Curso comprado aparece em "Meus cursos" e o vídeo toca.
- [ ] Recuperação de senha envia o e-mail.
- [ ] Nenhum erro visível no console nas páginas acima.

> `[ADAPTAR]` Troque os itens pelos fluxos vitais do produto do cliente.
> Smoke bom é curto: se passar de 30 minutos, virou regressão.

## Quando rodar regressão completa

- Mudança estrutural (novo checkout, nova autenticação, migração de dados).
- Muitas correções de uma vez (ex.: mais de 15 bugs na mesma versão).
- Véspera do lançamento, como última validação.
- Troca de ambiente (staging → produção): smoke completo em produção.

## Matriz de cobertura (exemplo)

| Módulo | Checklist | Smoke | Regressão direcionada | Automatizado |
|---|---|---|---|---|
| Autenticação | ✅ | ✅ | ✅ | ✅ |
| Catálogo/busca | ✅ | ✅ | ✅ | Parcial |
| Carrinho/checkout | ✅ | ✅ | ✅ | ✅ |
| Player/progresso | ✅ | ✅ | ✅ | — |
| Perfil | ✅ | — | ✅ | — |
| Notificações/e-mails | ✅ | Parcial | ✅ | — |
| Responsivo | ✅ | ✅ | Parcial | — |

Legenda: ✅ coberto · Parcial = só os cenários principais · — = manual sob demanda.

## Critérios de aprovação de uma versão

Uma versão é considerada **aprovada para a próxima etapa** quando:

1. Smoke test 100% verde.
2. Nenhum bug **crítico** em aberto ou com reteste reprovado.
3. Bugs **altos** corrigidos e retestados, ou com risco aceito por escrito
   pelo cliente.
4. Regressão direcionada executada nos módulos alterados, sem bug novo de
   severidade alta ou crítica.
5. Planilha e dashboard atualizados refletindo o estado real.

Se qualquer item falhar, a versão volta para correção com o motivo registrado
na planilha — sem "aprovação verbal" que depois ninguém lembra.

## Boas práticas

- **Nunca feche um bug sem reteste.** "Corrigido" é a palavra do dev;
  "Reteste aprovado" é a confirmação do QA.
- **Bug reprovado ganha evidência nova.** Print/vídeo da nova tentativa,
  ambiente e versão testada.
- **Regressão encontra bug novo?** Registre como bug novo (ID novo) e
  relacione ao módulo — não reabra um bug antigo sem relação.
- **Versão testada sempre anotada** (data/hora do deploy ou número da versão),
  para ninguém retestar na versão errada.
- **Automatize o smoke** quando o cliente for lançar versões com frequência:
  é o roteiro que mais se repete e o primeiro candidato a Playwright/Cypress.
