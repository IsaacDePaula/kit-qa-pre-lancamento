#!/usr/bin/env python3
"""
Gera a planilha de bugs do Kit de QA Pré-Lançamento.

Uso:
    python gerar_planilha.py
    python gerar_planilha.py --cliente "Empresa Exemplo" --projeto "Plataforma de cursos"
    python gerar_planilha.py --saida templates/planilha-de-bugs.xlsx --sem-exemplos

A planilha gerada contém três abas:
    - Bugs: registro de defeitos com validações e formatação condicional
    - Dashboard: contagens automáticas por severidade, status e reteste
    - Instruções: como preencher cada coluna

Autor: Isaac Furtado de Paula — QA / Automação de Testes
"""

from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

COLUNAS = [
    "ID",
    "Tela / Módulo",
    "Cenário",
    "Steps para reproduzir",
    "Resultado esperado",
    "Resultado obtido",
    "Severidade",
    "Prioridade",
    "Status",
    "Evidência",
    "Ambiente / Dispositivo",
    "Data",
    "Responsável",
    "Reteste",
]

SEVERIDADES = ["Crítica", "Alta", "Média", "Baixa"]
PRIORIDADES = ["Urgente", "Alta", "Média", "Baixa"]
STATUS = [
    "Novo",
    "Em análise",
    "Em correção",
    "Corrigido (aguardando reteste)",
    "Reteste aprovado",
    "Reteste reprovado",
    "Fechado",
    "Não reproduzível",
    "Duplicado",
]
RETESTES = ["Pendente", "Aprovado", "Reprovado", "N/A"]

LARGURAS = [10, 20, 34, 42, 36, 36, 13, 13, 26, 24, 24, 13, 16, 14]

COR_CABECALHO = "1F3864"
COR_TITULO = "D9E2F3"

# Bugs fictícios de exemplo (plataforma de cursos online fictícia "EducaPlay").
# Servem apenas para demonstrar o formato de preenchimento.
BUGS_EXEMPLO = [
    [
        "BUG-001",
        "Checkout / Pagamento",
        "Pagamento com Pix aprovado não libera o curso",
        "1. Logar como aluno\n2. Adicionar o curso ao carrinho\n3. Finalizar compra com Pix\n4. Confirmar o pagamento\n5. Abrir 'Meus cursos'",
        "Curso liberado em 'Meus cursos' logo após a confirmação do Pix.",
        "Pagamento confirmado, mas o curso não aparece em 'Meus cursos'; só libera após logout/login.",
        "Crítica",
        "Urgente",
        "Novo",
        "video-checkout-pix.mp4",
        "Produção (staging) / Chrome 131, Windows 11",
        date(2026, 12, 10),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-002",
        "Login",
        "Botão de login aceita cliques repetidos e trava a tela",
        "1. Abrir a tela de login\n2. Preencher e-mail e senha válidos\n3. Clicar 5x seguidas no botão 'Entrar'",
        "Botão desabilitado após o primeiro clique, com indicador de carregamento.",
        "Tela congela por ~10s e exibe erro genérico; é preciso recarregar a página.",
        "Alta",
        "Alta",
        "Em análise",
        "print-login-travado.png",
        "Staging / Firefox 133, Windows 11",
        date(2026, 12, 10),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-003",
        "Cadastro",
        "Cadastro aceita CPF inválido",
        "1. Abrir 'Criar conta'\n2. Preencher nome e e-mail válidos\n3. Informar CPF 111.111.111-11\n4. Enviar o formulário",
        "Mensagem de erro 'CPF inválido' e cadastro bloqueado.",
        "Cadastro concluído normalmente com CPF inválido.",
        "Alta",
        "Média",
        "Novo",
        "print-cadastro-cpf.png",
        "Staging / Chrome 131, Android 14 (Moto G)",
        date(2026, 12, 10),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-004",
        "Player de vídeo",
        "Progresso da aula não é salvo ao fechar a aba",
        "1. Logar como aluno\n2. Assistir 50% de uma aula\n3. Fechar a aba\n4. Reabrir a aula",
        "Aula retoma do ponto onde parou (50%).",
        "Aula reinicia do zero e o progresso volta a 0%.",
        "Média",
        "Alta",
        "Corrigido (aguardando reteste)",
        "video-progresso-aula.mp4",
        "Staging / Safari 18, iPhone 13",
        date(2026, 12, 11),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-005",
        "Busca / Filtros",
        "Filtro por categoria retorna cursos de outra categoria",
        "1. Abrir o catálogo\n2. Filtrar por 'Programação'\n3. Conferir os resultados",
        "Somente cursos de Programação na listagem.",
        "Aparecem 3 cursos de Design no meio dos resultados.",
        "Média",
        "Média",
        "Reteste aprovado",
        "print-filtro-categoria.png",
        "Staging / Chrome 131, Windows 11",
        date(2026, 12, 11),
        "Equipe dev",
        "Aprovado",
    ],
    [
        "BUG-006",
        "Perfil",
        "Foto de perfil maior que 2 MB falha sem mensagem",
        "1. Logar como aluno\n2. Abrir 'Meu perfil'\n3. Enviar foto de 5 MB",
        "Mensagem clara informando o limite de 2 MB.",
        "Nada acontece: sem erro, sem sucesso e a foto antiga permanece.",
        "Baixa",
        "Baixa",
        "Novo",
        "print-foto-perfil.png",
        "Staging / Edge 131, Windows 11",
        date(2026, 12, 11),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-007",
        "Recuperação de senha",
        "Link de recuperação de senha expira em menos de 1 minuto",
        "1. Clicar em 'Esqueci minha senha'\n2. Abrir o e-mail recebido\n3. Aguardar 2 minutos\n4. Clicar no link",
        "Link válido por pelo menos 30 minutos, conforme texto do e-mail.",
        "Link já expirado após 2 minutos; usuário precisa pedir outro.",
        "Alta",
        "Alta",
        "Em correção",
        "print-link-expirado.png",
        "Staging / Chrome 131, Android 14",
        date(2026, 12, 11),
        "Equipe dev",
        "Pendente",
    ],
    [
        "BUG-008",
        "Certificado",
        "Nome no certificado sai cortado quando é longo",
        "1. Concluir um curso com usuário de nome longo\n2. Emitir o certificado\n3. Baixar o PDF",
        "Nome completo legível no certificado.",
        "Nome cortado na margem direita do PDF, sem quebra de linha.",
        "Baixa",
        "Média",
        "Fechado",
        "certificado-exemplo.pdf",
        "Staging / Chrome 131, Windows 11",
        date(2026, 12, 12),
        "Equipe dev",
        "Aprovado",
    ],
]


def _estilo_cabecalho(celula) -> None:
    celula.font = Font(bold=True, color="FFFFFF", size=11)
    celula.fill = PatternFill("solid", fgColor=COR_CABECALHO)
    celula.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)


def _criar_aba_bugs(wb: Workbook, com_exemplos: bool) -> None:
    ws = wb.active
    ws.title = "Bugs"
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.print_title_rows = "1:1"

    for indice, (coluna, largura) in enumerate(zip(COLUNAS, LARGURAS), start=1):
        celula = ws.cell(row=1, column=indice, value=coluna)
        _estilo_cabecalho(celula)
        ws.column_dimensions[get_column_letter(indice)].width = largura
    ws.row_dimensions[1].height = 32

    if com_exemplos:
        for linha, bug in enumerate(BUGS_EXEMPLO, start=2):
            for coluna, valor in enumerate(bug, start=1):
                celula = ws.cell(row=linha, column=coluna, value=valor)
                celula.alignment = Alignment(vertical="top", wrap_text=True)
                if coluna == 12:  # Data
                    celula.number_format = "DD/MM/YYYY"
            ws.row_dimensions[linha].height = 78

    ultima_linha = 200
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUNAS))}{ultima_linha}"

    validacoes = [
        (SEVERIDADES, "G", "Severidade"),
        (PRIORIDADES, "H", "Prioridade"),
        (STATUS, "I", "Status"),
        (RETESTES, "N", "Reteste"),
    ]
    for opcoes, letra, nome in validacoes:
        dv = DataValidation(
            type="list",
            formula1='"' + ",".join(opcoes) + '"',
            allow_blank=True,
            showDropDown=False,
            promptTitle=nome,
            prompt=f"Selecione: {', '.join(opcoes)}",
            errorTitle="Valor inválido",
            error=f"Use uma das opções da lista de {nome}.",
            errorStyle="warning",
        )
        ws.add_data_validation(dv)
        dv.add(f"{letra}2:{letra}{ultima_linha}")

    # Formatação condicional: severidade (coluna G)
    cores_severidade = {
        "Crítica": ("F8CBAD", "7B1F00"),
        "Alta": ("FCE4D6", "7B3F00"),
        "Média": ("FFF2CC", "7F6000"),
        "Baixa": ("E2EFDA", "375623"),
    }
    for valor, (fundo, fonte) in cores_severidade.items():
        ws.conditional_formatting.add(
            f"G2:G{ultima_linha}",
            CellIsRule(
                operator="equal",
                formula=[f'"{valor}"'],
                fill=PatternFill("solid", fgColor=fundo),
                font=Font(bold=True, color=fonte),
            ),
        )

    # Formatação condicional: status que exige atenção (coluna I)
    ws.conditional_formatting.add(
        f"I2:I{ultima_linha}",
        FormulaRule(
            formula=['$I2="Reteste reprovado"'],
            fill=PatternFill("solid", fgColor="F8CBAD"),
            font=Font(bold=True, color="7B1F00"),
        ),
    )
    ws.conditional_formatting.add(
        f"I2:I{ultima_linha}",
        FormulaRule(
            formula=['OR($I2="Reteste aprovado",$I2="Fechado")'],
            fill=PatternFill("solid", fgColor="E2EFDA"),
            font=Font(color="375623"),
        ),
    )


def _criar_aba_dashboard(wb: Workbook, cliente: str, projeto: str) -> None:
    ws = wb.create_sheet("Dashboard")
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 1
    ws.column_dimensions["A"].width = 42
    ws.column_dimensions["B"].width = 18
    ws.column_dimensions["C"].width = 18

    titulo = ws["A1"]
    titulo.value = "Dashboard de Bugs — Kit de QA Pré-Lançamento"
    titulo.font = Font(bold=True, size=14, color=COR_CABECALHO)
    ws.merge_cells("A1:C1")
    ws["A2"] = f"Cliente: {cliente}   |   Projeto: {projeto}"
    ws["A2"].font = Font(italic=True, size=11)
    ws.merge_cells("A2:C2")
    ws["A3"] = "As contagens abaixo são automáticas (fórmulas sobre a aba Bugs)."
    ws.merge_cells("A3:C3")

    def secao(linha: int, texto: str) -> int:
        celula = ws.cell(row=linha, column=1, value=texto)
        celula.font = Font(bold=True, size=12, color=COR_CABECALHO)
        celula.fill = PatternFill("solid", fgColor=COR_TITULO)
        ws.merge_cells(start_row=linha, start_column=1, end_row=linha, end_column=3)
        return linha + 1

    def item(linha: int, rotulo: str, formula: str, percentual: bool = False) -> int:
        ws.cell(row=linha, column=1, value=rotulo)
        celula = ws.cell(row=linha, column=2, value=formula)
        celula.font = Font(bold=True)
        celula.alignment = Alignment(horizontal="center")
        if percentual:
            celula.number_format = "0.0%"
        return linha + 1

    linha = 5
    linha = secao(linha, "Visão geral")
    linha_total = linha
    linha = item(linha, "Total de bugs registrados", "=COUNTA(Bugs!A2:A1000)")
    linha = item(
        linha,
        "Bugs em aberto (não fechados/aprovados)",
        '=SUMPRODUCT((Bugs!A2:A1000<>"")*(Bugs!I2:I1000<>"Fechado")'
        '*(Bugs!I2:I1000<>"Reteste aprovado")*(Bugs!I2:I1000<>"Duplicado"))',
    )
    linha = item(
        linha,
        "Aguardando reteste",
        '=COUNTIF(Bugs!I2:I1000,"Corrigido (aguardando reteste)")',
    )
    linha = item(
        linha,
        "Taxa de fechamento",
        f'=IF(B{linha_total}=0,0,(COUNTIF(Bugs!I2:I1000,"Fechado")'
        f'+COUNTIF(Bugs!I2:I1000,"Reteste aprovado"))/B{linha_total})',
        percentual=True,
    )
    linha += 1

    linha = secao(linha, "Por severidade")
    for severidade in SEVERIDADES:
        linha = item(
            linha, severidade, f'=COUNTIF(Bugs!G2:G1000,"{severidade}")'
        )
    linha += 1

    linha = secao(linha, "Por status")
    for status in STATUS:
        linha = item(linha, status, f'=COUNTIF(Bugs!I2:I1000,"{status}")')
    linha += 1

    linha = secao(linha, "Por reteste")
    for reteste in RETESTES:
        linha = item(linha, reteste, f'=COUNTIF(Bugs!N2:N1000,"{reteste}")')


def _criar_aba_instrucoes(wb: Workbook) -> None:
    ws = wb.create_sheet("Instruções")
    ws.column_dimensions["A"].width = 28
    ws.column_dimensions["B"].width = 110
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1

    titulo = ws["A1"]
    titulo.value = "Como usar esta planilha de bugs"
    titulo.font = Font(bold=True, size=14, color=COR_CABECALHO)
    ws.merge_cells("A1:B1")

    instrucoes = [
        ("Regra de ouro", "Um bug por linha. Título (Cenário) curto e claro: o que quebra, onde quebra."),
        ("ID", "Código único e sequencial (BUG-001, BUG-002...). Nunca reutilize um ID."),
        ("Tela / Módulo", "Onde o problema acontece (ex.: Login, Checkout, Player de vídeo)."),
        ("Cenário", "Resumo do problema em uma frase, do ponto de vista do usuário."),
        ("Steps para reproduzir", "Passo a passo numerado, do zero até o erro. Inclua dados usados (usuário de teste, valores). Quem lê precisa reproduzir sem perguntar nada."),
        ("Resultado esperado", "O que deveria acontecer, conforme regra de negócio ou comportamento padrão."),
        ("Resultado obtido", "O que realmente aconteceu. Seja factual: mensagem exibida, tela travada, valor errado."),
        ("Severidade", "Impacto técnico/negócio: Crítica (impede uso/pagamento), Alta (função importante quebrada), Média (contorno existe), Baixa (visual/texto)."),
        ("Prioridade", "Urgência de correção combinada com o cliente. Severidade ≠ prioridade: um bug visual na home pode ser prioridade alta."),
        ("Status", "Novo → Em análise → Em correção → Corrigido (aguardando reteste) → Reteste aprovado/reprovado → Fechado. Use 'Não reproduzível' ou 'Duplicado' quando aplicável."),
        ("Evidência", "Nome/link do print, vídeo ou log que prova o bug. Sem evidência, o bug volta."),
        ("Ambiente / Dispositivo", "Onde foi encontrado: staging/produção, navegador e versão, sistema, aparelho. Ex.: Staging / Chrome 131, Android 14."),
        ("Data", "Data em que o bug foi registrado."),
        ("Responsável", "Quem está com a correção (pessoa ou equipe)."),
        ("Reteste", "Pendente até a correção chegar; depois Aprovado (corrigido) ou Reprovado (continua quebrando — reabra o status)."),
        ("Dashboard", "Não edite: as contagens são fórmulas automáticas sobre a aba Bugs."),
        ("Exemplos", "As linhas de exemplo são fictícias (plataforma 'EducaPlay'). Apague-as ao iniciar um projeto real ou gere a planilha com --sem-exemplos."),
    ]

    linha = 3
    for campo, texto in instrucoes:
        celula_campo = ws.cell(row=linha, column=1, value=campo)
        celula_campo.font = Font(bold=True, color=COR_CABECALHO)
        celula_campo.alignment = Alignment(vertical="top", wrap_text=True)
        celula_texto = ws.cell(row=linha, column=2, value=texto)
        celula_texto.alignment = Alignment(vertical="top", wrap_text=True)
        ws.row_dimensions[linha].height = 30 if len(texto) < 140 else 45
        linha += 1


def criar_planilha(
    cliente: str = "Cliente Exemplo (fictício)",
    projeto: str = "Plataforma de cursos online EducaPlay (fictícia)",
    com_exemplos: bool = True,
) -> Workbook:
    """Monta a planilha de bugs completa e retorna o Workbook."""
    wb = Workbook()
    _criar_aba_bugs(wb, com_exemplos)
    _criar_aba_dashboard(wb, cliente, projeto)
    _criar_aba_instrucoes(wb)
    wb.properties.creator = "Isaac Furtado de Paula"
    wb.properties.title = f"Planilha de Bugs — {projeto}"
    wb.properties.description = (
        "Registro de bugs do Kit de QA Pré-Lançamento (Isaac Furtado de Paula)."
    )
    return wb


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera a planilha de bugs do Kit de QA Pré-Lançamento."
    )
    parser.add_argument("--cliente", default="Cliente Exemplo (fictício)")
    parser.add_argument(
        "--projeto", default="Plataforma de cursos online EducaPlay (fictícia)"
    )
    parser.add_argument(
        "--saida",
        default=str(Path(__file__).parent / "templates" / "planilha-de-bugs.xlsx"),
        help="Caminho do arquivo .xlsx de saída.",
    )
    parser.add_argument(
        "--sem-exemplos",
        action="store_true",
        help="Gera a planilha vazia, sem os bugs fictícios de exemplo.",
    )
    args = parser.parse_args()

    saida = Path(args.saida)
    saida.parent.mkdir(parents=True, exist_ok=True)
    wb = criar_planilha(
        cliente=args.cliente,
        projeto=args.projeto,
        com_exemplos=not args.sem_exemplos,
    )
    wb.save(saida)
    print(f"Planilha gerada: {saida}")


if __name__ == "__main__":
    main()
