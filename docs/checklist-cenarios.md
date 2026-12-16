# Checklist de Cenários de Teste — 130 itens

> Checklist reutilizável do Kit de QA Pré-Lançamento. Marque cada item como
> executado (`[x]`), anote o resultado (passou / bug `BUG-XXX` / bloqueado /
> não se aplica) e adapte os itens ao produto do cliente: apague o que não
> existe e acrescente as regras de negócio específicas.

**Produto:** `[ADAPTAR]` · **Ambiente:** `[ADAPTAR]` · **Versão/data:** `[ADAPTAR]`

## 1. Autenticação (12)

- [ ] Login com e-mail e senha válidos entra na área logada
- [ ] Login com senha errada mostra erro claro e não entra
- [ ] Login com e-mail não cadastrado mostra erro sem revelar se a conta existe
- [ ] Login com campos vazios valida antes de enviar
- [ ] Login com e-mail em formato inválido é bloqueado com mensagem
- [ ] "Esqueci minha senha" envia e-mail e o link redefine a senha
- [ ] Link de recuperação expirado/usado mostra erro e permite pedir outro
- [ ] Logout encerra a sessão e voltar no navegador não reabre a área logada
- [ ] Acessar URL protegida sem login redireciona para o login
- [ ] Sessão expirada pede login de novo sem perder o que foi digitado (quando aplicável)
- [ ] Cliques repetidos no botão de login não travam nem duplicam requisições
- [ ] Usuário sem permissão não acessa áreas/funções de administrador

## 2. Cadastro (10)

- [ ] Cadastro com dados válidos cria a conta e confirma (tela e/ou e-mail)
- [ ] Cadastro com e-mail já existente mostra erro amigável
- [ ] Senha fraca/curta é recusada com a regra explicada
- [ ] Confirmação de senha diferente da senha é bloqueada
- [ ] Campos obrigatórios vazios são destacados um a um
- [ ] CPF/CNPJ inválido é recusado (quando o cadastro pede documento)
- [ ] Telefone com máscara aceita formatos comuns e valida dígitos
- [ ] Aceite de termos/privacidade é obrigatório quando exigido
- [ ] Cadastro duplicado por clique duplo não cria duas contas
- [ ] E-mail de boas-vindas chega com links funcionando

## 3. Navegação (10)

- [ ] Menu principal leva a todas as páginas sem link quebrado (404)
- [ ] Logo volta para a página inicial
- [ ] Breadcrumbs/voltar funcionam sem perder filtros ou dados
- [ ] Links externos abrem no destino certo (nova aba quando esperado)
- [ ] Página inexistente mostra 404 amigável com caminho de volta
- [ ] Rodapé: termos, privacidade e contato abrem corretamente
- [ ] Rolagem e âncoras internas chegam na seção certa
- [ ] Botão voltar/avançar do navegador não quebra o estado da tela
- [ ] Múltiplas abas abertas não corrompem sessão nem dados
- [ ] URLs amigáveis/compartilháveis abrem a página certa logado e deslogado

## 4. Formulários (12)

- [ ] Formulário válido envia e mostra confirmação clara
- [ ] Campos obrigatórios vazios impedem o envio com mensagens por campo
- [ ] Formatos inválidos (e-mail, data, valor) são recusados com exemplo do formato
- [ ] Limites de caracteres são respeitados e avisados
- [ ] Caracteres especiais, acentos e emojis não quebram o envio
- [ ] Espaços extras no início/fim são tratados (trim) onde faz sentido
- [ ] Valores extremos (0, negativo, muito grande) são validados
- [ ] Máscaras (telefone, CPF, CEP, moeda) formatam sem travar a digitação
- [ ] Erro do servidor ao enviar mostra mensagem e mantém os dados digitados
- [ ] Clique duplo em "Enviar" não duplica o registro
- [ ] Upload aceita formatos/tamanhos permitidos e recusa os demais com mensagem
- [ ] Autocompletar do navegador não preenche campos errados

## 5. Busca e filtros (10)

- [ ] Busca por termo existente retorna resultados relevantes
- [ ] Busca sem resultado mostra estado vazio com sugestão (não tela em branco)
- [ ] Busca ignora maiúsculas/minúsculas e acentos
- [ ] Filtros combinados retornam apenas itens que atendem a todos
- [ ] Limpar filtros restaura a listagem completa
- [ ] Ordenação (preço, nome, data) ordena de verdade, crescente e decrescente
- [ ] Paginação/scroll infinito carrega sem repetir nem pular itens
- [ ] Contador de resultados bate com os itens exibidos
- [ ] Termo de busca com caracteres especiais não quebra a página
- [ ] Voltar da página do item mantém busca e filtros aplicados

## 6. Carrinho, checkout e pagamento (14)

- [ ] Adicionar item ao carrinho atualiza contador e total
- [ ] Remover item e alterar quantidade recalculam subtotal, frete e total
- [ ] Carrinho vazio mostra estado vazio e impede checkout
- [ ] Cupom válido aplica desconto; cupom inválido/expirado mostra erro
- [ ] Checkout pede somente dados necessários e valida cada etapa
- [ ] Pagamento com Pix gera QR/copia-e-cola e confirma automaticamente
- [ ] Pix expirado/não pago não libera o pedido e permite gerar outro
- [ ] Cartão aprovado confirma o pedido; recusado mostra motivo e permite tentar de novo
- [ ] Clique duplo em "Pagar" não gera cobrança duplicada
- [ ] Fechar/atualizar a página durante o pagamento não perde nem duplica o pedido
- [ ] Confirmação do pedido chega na tela e por e-mail/WhatsApp
- [ ] Produto/acesso é liberado logo após a confirmação do pagamento
- [ ] Preços, impostos e frete exibidos batem com o valor cobrado
- [ ] Reembolso/cancelamento segue a regra combinada e revoga o acesso quando aplicável

## 7. Perfil e conta (10)

- [ ] Editar nome/dados salva e reflete em toda a plataforma
- [ ] Trocar e-mail exige confirmação e atualiza o login
- [ ] Trocar senha pede senha atual e invalida sessões antigas (quando aplicável)
- [ ] Foto de perfil aceita formatos válidos e recusa arquivo grande com mensagem
- [ ] Dados de outro usuário nunca aparecem no meu perfil (troca de IDs na URL)
- [ ] Histórico de pedidos/compras lista tudo com status corretos
- [ ] Assinatura ativa, vencida e cancelada mostram estados e acessos corretos
- [ ] Excluir conta (LGPD) funciona ou explica o canal para solicitar
- [ ] Preferências de notificação são respeitadas
- [ ] Endereços salvos podem ser criados, editados e excluídos

## 8. Notificações (8)

- [ ] E-mail de boas-vindas chega e os links funcionam
- [ ] E-mail de compra/pagamento confirmado chega com dados corretos
- [ ] E-mail de recuperação de senha chega rápido e o link funciona
- [ ] Notificações internas (sino/badge) aparecem e somem ao ler
- [ ] Mensagens de sucesso/erro são claras e somem no tempo certo
- [ ] Lembretes (vencimento, abandono) disparam no prazo combinado
- [ ] Descadastro de e-mails de marketing funciona sem bloquear os transacionais
- [ ] Nenhum e-mail vaza dados de outro usuário

## 9. Mobile e responsivo (10)

- [ ] Layout em 360×640 sem rolagem horizontal nem texto cortado
- [ ] Menu mobile abre, fecha e navega em todas as páginas
- [ ] Botões e links têm área de toque confortável (sem clique no vizinho)
- [ ] Formulários usam teclado certo (numérico para telefone/valor)
- [ ] Tabelas/listas se adaptam sem esconder ações essenciais
- [ ] Imagens e vídeos redimensionam sem distorcer nem estourar a tela
- [ ] Checkout completo funciona no celular do início ao fim
- [ ] Girar o aparelho (retrato/paisagem) não quebra a tela nem perde dados
- [ ] Tablet (768×1024) exibe layout intermediário coerente
- [ ] Desktop largo (1920×1080) não estica o conteúdo de forma ilegível

## 10. Performance percebida (8)

- [ ] Página inicial carrega o conteúdo principal em tempo aceitável (sem tela branca longa)
- [ ] Listagens com muitos itens não travam a rolagem
- [ ] Busca/filtros respondem sem espera excessiva e mostram carregamento
- [ ] Imagens otimizadas: sem fotos gigantes segurando a página
- [ ] Vídeo/player inicia rápido e não reinicia sozinho
- [ ] Estados de carregamento (skeleton/spinner) aparecem onde há espera
- [ ] Queda de conexão mostra erro tratável, não tela quebrada
- [ ] Voltar para página já visitada é rápido (cache funcionando)

## 11. Acessibilidade básica (8)

- [ ] Contraste de texto suficiente em botões, links e textos pequenos
- [ ] Navegação por teclado alcança links, botões e campos em ordem lógica
- [ ] Foco visível ao navegar por teclado
- [ ] Imagens relevantes têm texto alternativo; decorativas são ignoradas
- [ ] Campos de formulário têm rótulos associados (não só placeholder)
- [ ] Erros de formulário são anunciados em texto, não só por cor
- [ ] Zoom de 200% não quebra layout nem esconde ações
- [ ] Títulos de página e cabeçalhos descrevem o conteúdo

## 12. Segurança básica (10)

- [ ] Senhas não aparecem em texto puro em tela, e-mail ou URL
- [ ] Tentativas repetidas de login são limitadas/bloqueadas temporariamente
- [ ] Usuário comum não acessa rotas de admin digitando a URL
- [ ] Trocar o ID na URL não expõe pedido/perfil de outro usuário
- [ ] Upload recusa arquivos executáveis e tipos não permitidos
- [ ] Campos de texto não executam script colado (XSS básico)
- [ ] HTTPS ativo em todas as páginas, sem conteúdo misto
- [ ] Sessão encerra após logout em todas as abas
- [ ] Dados sensíveis não ficam expostos em mensagens de erro técnicas
- [ ] Links de recuperação/convite são únicos, expiram e não são reutilizáveis

## 13. SEO e conteúdo (8)

- [ ] Título e descrição únicos e corretos nas páginas principais
- [ ] Compartilhar o link mostra título, descrição e imagem (Open Graph)
- [ ] Textos sem erro de português, placeholder esquecido ou "lorem ipsum"
- [ ] Preços, prazos e condições iguais em todas as páginas
- [ ] Favicon presente e correto
- [ ] Página 404 e páginas de erro com texto amigável
- [ ] Sitemap/robots presentes quando o site é público
- [ ] Datas, telefones e e-mails de contato atualizados

---

**Total: 130 cenários.** Ao finalizar, registre: executados ___ / 130 ·
passaram ___ · bugs abertos ___ (IDs na planilha) · bloqueados ___ ·
não se aplica ___.
