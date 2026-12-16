# Template de Evidência de Teste

> Evidência boa é a que prova o bug (ou a correção) sem precisar de
> explicação longa. Use este modelo para organizar prints, vídeos e logs de
> cada rodada.

## Padrão de nomes de arquivo

```
BUG-001_print-checkout-pix.png
BUG-001_video-reproducao.mp4
BUG-001_log-console.txt
BUG-001_reteste-aprovado.png
CT-001_print-confirmacao-pedido.png
```

Regras: comece pelo ID do bug/caso, nome curto sem espaços nem acentos,
extensão correta. Evidência sem ID vira arquivo perdido.

## O que capturar

### Print (imagem)

- [ ] Tela inteira, não só o erro recortado (contexto importa)
- [ ] URL visível na barra do navegador, quando for web
- [ ] Mensagem de erro legível, sem zoom borrado
- [ ] Dados sensíveis apagados/borrados (senhas, documentos, cartões reais)
- [ ] Destaque (seta/círculo) no ponto do problema, se não for óbvio

### Vídeo (reprodução)

- [ ] Começa do passo 1 dos steps, não do meio
- [ ] Curto: ideal até 1 minuto; corte esperas longas
- [ ] Mostra o resultado obtido no fim, parado por 2–3 segundos
- [ ] Sem áudio com dados pessoais; narração é opcional

### Log / console

- [ ] Erros do console do navegador (F12 → Console) copiados em `.txt`
- [ ] Requisição que falhou (aba Network): URL, status e resposta
- [ ] Horário do erro anotado, para cruzar com o log do servidor

## Registro da evidência

| Campo | Valor |
|---|---|
| Bug / caso relacionado | BUG-XXX / CT-XXX |
| Tipo | Print / Vídeo / Log |
| Arquivo | |
| Ambiente / dispositivo | |
| Data e hora | |
| O que a evidência prova | [Uma frase: "Pix confirmado e curso ausente em Meus cursos"] |

## Reteste

Ao retestar uma correção, capture a evidência do **mesmo ângulo** da
evidência original (mesma tela, mesmos steps) mostrando o comportamento
correto. Antes × depois lado a lado encerra qualquer discussão sobre
"corrigiu ou não corrigiu".
