# Template de Reporte de Bug

> Copie este modelo para cada bug (ou preencha uma linha da planilha de bugs
> com os mesmos campos). Regra de ouro: quem lê precisa reproduzir o problema
> sem perguntar nada.

---

## BUG-XXX — [Título curto: o que quebra, onde quebra]

| Campo | Valor |
|---|---|
| Tela / Módulo | |
| Severidade | Crítica / Alta / Média / Baixa |
| Prioridade | Urgente / Alta / Média / Baixa |
| Status | Novo |
| Ambiente / Dispositivo | Ex.: Staging / Chrome 131, Android 14 |
| Data | DD/MM/AAAA |
| Responsável | |
| Reteste | Pendente |

### Cenário

[Uma ou duas frases do ponto de vista do usuário: o que ele tentava fazer e
o que deu errado.]

### Steps para reproduzir

1. [Passo inicial, desde o login/abertura da página]
2. [Dados usados: usuário de teste, valores, arquivo]
3. [...]
4. [Ação que dispara o erro]

### Resultado esperado

[O que deveria acontecer, conforme regra de negócio ou comportamento padrão.]

### Resultado obtido

[O que realmente aconteceu: mensagem exibida, tela travada, valor errado.
Seja factual, sem opinião.]

### Evidência

- [ ] Print da tela com o erro visível: `print-bug-xxx.png`
- [ ] Vídeo curto reproduzindo os steps: `video-bug-xxx.mp4`
- [ ] Log/console (se houver): `log-bug-xxx.txt`

### Observações

[Frequência (sempre / às vezes), contorno conhecido, relação com outro bug,
sugestão de correção se tiver.]

---

## Exemplo preenchido (fictício)

## BUG-001 — Pagamento com Pix aprovado não libera o curso

| Campo | Valor |
|---|---|
| Tela / Módulo | Checkout / Pagamento |
| Severidade | Crítica |
| Prioridade | Urgente |
| Status | Novo |
| Ambiente / Dispositivo | Staging / Chrome 131, Windows 11 |
| Data | 10/12/2026 |
| Responsável | Equipe dev |
| Reteste | Pendente |

### Cenário

Aluno paga um curso via Pix, recebe a confirmação, mas o curso não aparece em
"Meus cursos".

### Steps para reproduzir

1. Logar como aluno (`aluno.teste@exemplo.com`)
2. Adicionar o curso "Python do Zero" ao carrinho
3. Finalizar a compra escolhendo Pix
4. Confirmar o pagamento no sandbox do gateway
5. Abrir "Meus cursos"

### Resultado esperado

Curso liberado em "Meus cursos" logo após a confirmação do Pix.

### Resultado obtido

Pagamento confirmado na tela, mas o curso não aparece em "Meus cursos"; só
libera depois de fazer logout e login novamente.

### Evidência

- [x] Vídeo: `video-checkout-pix.mp4`
- [x] Print da confirmação: `print-pix-confirmado.png`

### Observações

Acontece em 100% das tentativas com Pix. Com cartão, a liberação é imediata.
Contorno temporário: pedir para o aluno sair e entrar de novo.
