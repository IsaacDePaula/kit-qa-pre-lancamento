"""Testes do gerador da planilha de bugs (gerar_planilha.py)."""

import sys
from pathlib import Path

import pytest
from openpyxl import load_workbook

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from gerar_planilha import (  # noqa: E402
    COLUNAS,
    PRIORIDADES,
    RETESTES,
    SEVERIDADES,
    STATUS,
    criar_planilha,
)


@pytest.fixture(scope="module")
def planilha_com_exemplos(tmp_path_factory):
    caminho = tmp_path_factory.mktemp("planilha") / "bugs.xlsx"
    criar_planilha().save(caminho)
    return load_workbook(caminho)


@pytest.fixture(scope="module")
def planilha_vazia(tmp_path_factory):
    caminho = tmp_path_factory.mktemp("planilha-vazia") / "bugs.xlsx"
    criar_planilha(com_exemplos=False).save(caminho)
    return load_workbook(caminho)


def test_abas_esperadas(planilha_com_exemplos):
    assert planilha_com_exemplos.sheetnames == ["Bugs", "Dashboard", "Instruções"]


def test_colunas_da_aba_bugs(planilha_com_exemplos):
    ws = planilha_com_exemplos["Bugs"]
    cabecalho = [ws.cell(row=1, column=i).value for i in range(1, len(COLUNAS) + 1)]
    assert cabecalho == COLUNAS
    assert len(COLUNAS) == 14


def test_bugs_de_exemplo_preenchidos(planilha_com_exemplos):
    ws = planilha_com_exemplos["Bugs"]
    ids = [ws.cell(row=linha, column=1).value for linha in range(2, 10)]
    assert ids == [f"BUG-00{i}" for i in range(1, 9)]
    # Formato do Isaac: cenário, steps, esperado e obtido preenchidos
    for linha in range(2, 10):
        for coluna in (3, 4, 5, 6):  # Cenário, Steps, Esperado, Obtido
            assert ws.cell(row=linha, column=coluna).value
        assert ws.cell(row=linha, column=7).value in SEVERIDADES
        assert ws.cell(row=linha, column=8).value in PRIORIDADES
        assert ws.cell(row=linha, column=9).value in STATUS
        assert ws.cell(row=linha, column=14).value in RETESTES


def test_planilha_sem_exemplos(planilha_vazia):
    ws = planilha_vazia["Bugs"]
    assert ws.cell(row=2, column=1).value is None


def test_validacoes_de_dados(planilha_com_exemplos):
    ws = planilha_com_exemplos["Bugs"]
    validacoes = list(ws.data_validations.dataValidation)
    assert len(validacoes) == 4
    formulas = " ".join(dv.formula1 for dv in validacoes)
    for opcao in SEVERIDADES + STATUS + RETESTES:
        assert opcao in formulas
    intervalos = {str(dv.sqref) for dv in validacoes}
    assert any("G2:G200" in i for i in intervalos)  # Severidade
    assert any("I2:I200" in i for i in intervalos)  # Status


def test_formatacao_profissional(planilha_com_exemplos):
    ws = planilha_com_exemplos["Bugs"]
    assert ws.freeze_panes == "A2"
    assert ws.auto_filter.ref is not None
    assert "A1" in ws.auto_filter.ref
    # Cabeçalho em negrito e formatação condicional presente
    # (4 regras de severidade em G + 2 regras de status em I)
    assert ws.cell(row=1, column=1).font.bold
    total_regras = sum(len(cf.rules) for cf in ws.conditional_formatting)
    assert total_regras == 6


def test_dashboard_com_formulas(planilha_com_exemplos):
    ws = planilha_com_exemplos["Dashboard"]
    valores = [
        ws.cell(row=linha, column=2).value
        for linha in range(1, ws.max_row + 1)
    ]
    formulas = [v for v in valores if isinstance(v, str) and v.startswith("=")]
    assert any("COUNTA(Bugs!" in f for f in formulas)
    assert any('COUNTIF(Bugs!G' in f and "Crítica" in f for f in formulas)
    assert any('COUNTIF(Bugs!I' in f for f in formulas)
    assert any('COUNTIF(Bugs!N' in f for f in formulas)
    # Cliente/projeto aparecem no dashboard
    texto = " ".join(
        str(ws.cell(row=linha, column=1).value or "")
        for linha in range(1, ws.max_row + 1)
    )
    assert "EducaPlay" in texto


def test_cliente_e_projeto_personalizados(tmp_path):
    caminho = tmp_path / "cliente.xlsx"
    criar_planilha(cliente="Empresa X", projeto="App Y").save(caminho)
    wb = load_workbook(caminho)
    assert "Empresa X" in str(wb["Dashboard"]["A2"].value)
    assert "App Y" in str(wb["Dashboard"]["A2"].value)
