# Análise Estática — Antes × Depois (Issue #11)

Ferramentas: **pylint 4.1.5** (astroid 4.3.4) e **radon 6.0.1**, Python 3.15.2.
O código-fonte (`src/`) e os testes (`tests/`) foram analisados na `main` (commit `79b4289`), refatorados e analisados novamente.

---

## 1. Apontamentos iniciais (ANTES)

### 1.1 `pylint src`

```text
************* Module src
src/__init__.py:1:0: C0305: Trailing newlines (trailing-newlines)
************* Module src.calculadora_emprestimo
src/calculadora_emprestimo.py:1:0: C0114: Missing module docstring (missing-module-docstring)
src/calculadora_emprestimo.py:1:0: C0115: Missing class docstring (missing-class-docstring)
src/calculadora_emprestimo.py:5:0: C0115: Missing class docstring (missing-class-docstring)
src/calculadora_emprestimo.py:6:4: C0116: Missing function or method docstring (missing-function-docstring)
src/calculadora_emprestimo.py:25:4: C0116: Missing function or method docstring (missing-function-docstring)

-----------------------------------
Your code has been rated at 8.12/10
```

### 1.2 `pylint src tests`

```text
************* Module src
src/__init__.py:1:0: C0305: Trailing newlines (trailing-newlines)
************* Module src.calculadora_emprestimo
src/calculadora_emprestimo.py:1:0: C0114: Missing module docstring (missing-module-docstring)
src/calculadora_emprestimo.py:1:0: C0115: Missing class docstring (missing-class-docstring)
src/calculadora_emprestimo.py:5:0: C0115: Missing class docstring (missing-class-docstring)
src/calculadora_emprestimo.py:6:4: C0116: Missing function or method docstring (missing-function-docstring)
src/calculadora_emprestimo.py:25:4: C0116: Missing function or method docstring (missing-function-docstring)
************* Module tests
tests/__init__.py:1:0: C0305: Trailing newlines (trailing-newlines)
************* Module tests.test_rf02_multa
tests/test_rf02_multa.py:1:0: C0114: Missing module docstring (missing-module-docstring)
tests/test_rf02_multa.py:5:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:29:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:41:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:53:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:65:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:77:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:89:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:101:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:113:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:123:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf02_multa.py:133:0: C0116: Missing function or method docstring (missing-function-docstring)
************* Module tests.test_rf01_elegibilidade
tests/test_rf01_elegibilidade.py:1:0: C0114: Missing module docstring (missing-module-docstring)
tests/test_rf01_elegibilidade.py:6:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:17:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:28:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:39:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:50:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:59:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:68:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:77:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:86:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:95:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:104:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:113:0: C0116: Missing function or method docstring (missing-function-docstring)
tests/test_rf01_elegibilidade.py:122:0: C0116: Missing function or method docstring (missing-function-docstring)

-----------------------------------
Your code has been rated at 7.70/10
```

### 1.3 `radon cc src -s`

```text
src/calculadora_emprestimo.py
    C 5:0 CalculadoraEmprestimo - B (8)
    M 6:4 CalculadoraEmprestimo.validar_emprestimo - B (8)
    M 25:4 CalculadoraEmprestimo.calcular_multa - A (5)
    C 1:0 EmprestimoRecusadoError - A (1)
```

### 1.4 Resumo das anomalias

| Categoria | Código Pylint | Ocorrências | Onde |
| :--- | :--- | :---: | :--- |
| Docstring de módulo ausente | C0114 | 3 | `calculadora_emprestimo.py`, `test_rf01_elegibilidade.py`, `test_rf02_multa.py` |
| Docstring de classe ausente | C0115 | 2 | `EmprestimoRecusadoError`, `CalculadoraEmprestimo` |
| Docstring de função/método ausente | C0116 | 27 | 2 métodos de `CalculadoraEmprestimo` + 25 testes |
| Linhas em branco no fim do arquivo | C0305 | 2 | `src/__init__.py`, `tests/__init__.py` |
| Complexidade ciclomática B (8) | radon | 1 | `validar_emprestimo` (cadeia `if/elif/else` de perfis) |
| Números mágicos e duplicação | revisão manual | — | `3`, `10`, `2.50`, `5.00`, `150.0` em `calcular_multa`; tupla de perfis válidos repetida nos dois métodos |

---

## 2. Refatorações aplicadas

Em `src/calculadora_emprestimo.py`:

1. **Constantes nomeadas** para as regras de multa: `DIAS_TOLERANCIA = 3`, `LIMITE_DIAS_FAIXA_1 = 10`, `VALOR_DIA_FAIXA_1 = 2.50`, `VALOR_DIA_FAIXA_2 = 5.00`, `TETO_MULTA = 150.00` — elimina os números mágicos de `calcular_multa`.
2. **Dicionário de perfis** `REGRAS_PERFIL = {"GRADUACAO": (3, 15), "POS": (5, 30), "PROFESSOR": (10, 45)}` como fonte única de limite e prazo de cada perfil.
3. **Método auxiliar privado `_obter_regra_perfil(self, perfil)`**: valida o perfil (nulo ou desconhecido → `ValueError`) e retorna `(limite, prazo)`. Substitui a tupla de perfis duplicada em `validar_emprestimo` e `calcular_multa` e remove o `if/elif/else` de `validar_emprestimo` (B (8) → A (5)).
4. **Guard clause final** em `validar_emprestimo`: o teste do limite virou `if total > limite: raise ...` seguido de `return prazo`, deixando todas as recusas no mesmo formato.
5. **Docstrings** no módulo, nas duas classes e nos três métodos (incluindo as exceções lançadas).

Em `src/__init__.py`, `tests/__init__.py`, `tests/test_rf01_elegibilidade.py` e `tests/test_rf02_multa.py`:

6. **Docstrings de pacote/módulo** e uma docstring de uma linha em cada um dos 25 testes; remoção das linhas em branco finais dos `__init__.py`. Nenhuma linha de lógica, Arrange/Act/Assert ou asserção foi alterada.

**Contrato público preservado:** `CalculadoraEmprestimo`, `EmprestimoRecusadoError`, `validar_emprestimo(perfil, livros_atuais, livros_solicitados, possui_pendencia)` e `calcular_multa(dias_atraso, perfil)` mantêm nomes, assinaturas, retornos e tipos de exceção. Única diferença observável: a mensagem do `ValueError` de perfil inválido em `validar_emprestimo` passou a ser a mesma de `calcular_multa` (`"Perfil de usuário inválido."`), já que a validação agora é compartilhada; nenhum teste depende do texto da mensagem.

---

## 3. Resultados finais (DEPOIS)

### 3.1 `pylint src`

```text

-------------------------------------------------------------------
Your code has been rated at 10.00/10 (previous run: 8.12/10, +1.88)
```

### 3.2 `pylint src tests`

```text

-------------------------------------------------------------------
Your code has been rated at 10.00/10 (previous run: 7.70/10, +2.30)
```

### 3.3 `radon cc src -s`

```text
src/calculadora_emprestimo.py
    C 25:0 CalculadoraEmprestimo - A (5)
    M 38:4 CalculadoraEmprestimo.validar_emprestimo - A (5)
    M 58:4 CalculadoraEmprestimo.calcular_multa - A (4)
    M 28:4 CalculadoraEmprestimo._obter_regra_perfil - A (3)
    C 21:0 EmprestimoRecusadoError - A (1)
```

### 3.4 `pytest -v --cov=src --cov-branch --cov-report=term-missing`

```text
============================= test session starts ==============================
platform darwin -- Python 3.15.2, pytest-9.2.0, pluggy-1.7.0 -- /Users/rafaellpaiva/Developer/TDD/calculadora-emprestimo-tdd/venv/bin/python3.15
cachedir: .pytest_cache
rootdir: /Users/rafaellpaiva/Developer/TDD/calculadora-emprestimo-tdd
configfile: pytest.ini
testpaths: tests
plugins: cov-7.1.0, platformdirs-4.14.9
collecting ... collected 25 items

tests/test_rf01_elegibilidade.py::test_graduacao_limite_inferior_retorna_prazo_15_dias PASSED [  4%]
tests/test_rf01_elegibilidade.py::test_graduacao_limite_exato_3_livros_retorna_prazo_15_dias PASSED [  8%]
tests/test_rf01_elegibilidade.py::test_pos_limite_exato_5_livros_retorna_prazo_30_dias PASSED [ 12%]
tests/test_rf01_elegibilidade.py::test_professor_limite_exato_10_livros_retorna_prazo_45_dias PASSED [ 16%]
tests/test_rf01_elegibilidade.py::test_usuario_com_pendencia_lanca_emprestimo_recusado PASSED [ 20%]
tests/test_rf01_elegibilidade.py::test_graduacao_acima_do_limite_4_livros_lanca_emprestimo_recusado PASSED [ 24%]
tests/test_rf01_elegibilidade.py::test_pos_acima_do_limite_6_livros_lanca_emprestimo_recusado PASSED [ 28%]
tests/test_rf01_elegibilidade.py::test_professor_acima_do_limite_11_livros_lanca_emprestimo_recusado PASSED [ 32%]
tests/test_rf01_elegibilidade.py::test_livros_atuais_negativo_lanca_value_error PASSED [ 36%]
tests/test_rf01_elegibilidade.py::test_livros_solicitados_zero_lanca_value_error PASSED [ 40%]
tests/test_rf01_elegibilidade.py::test_livros_solicitados_negativo_lanca_value_error PASSED [ 44%]
tests/test_rf01_elegibilidade.py::test_perfil_nulo_lanca_value_error PASSED [ 48%]
tests/test_rf01_elegibilidade.py::test_perfil_desconhecido_lanca_value_error PASSED [ 52%]
tests/test_rf02_multa.py::test_multa_zero_com_0_dias PASSED              [ 56%]
tests/test_rf02_multa.py::test_multa_zero_com_3_dias PASSED              [ 60%]
tests/test_rf02_multa.py::test_multa_com_4_dias_de_atraso PASSED         [ 64%]
tests/test_rf02_multa.py::test_multa_com_10_dias_de_atraso PASSED        [ 68%]
tests/test_rf02_multa.py::test_multa_com_11_dias_de_atraso PASSED        [ 72%]
tests/test_rf02_multa.py::test_multa_com_34_dias_antes_do_teto PASSED    [ 76%]
tests/test_rf02_multa.py::test_multa_atinge_teto_exato_com_35_dias PASSED [ 80%]
tests/test_rf02_multa.py::test_multa_respeita_teto_com_36_dias PASSED    [ 84%]
tests/test_rf02_multa.py::test_multa_respeita_teto_com_atraso_muito_alto PASSED [ 88%]
tests/test_rf02_multa.py::test_multa_dias_negativos_lanca_erro PASSED    [ 92%]
tests/test_rf02_multa.py::test_multa_perfil_nulo_lanca_erro PASSED       [ 96%]
tests/test_rf02_multa.py::test_multa_perfil_desconhecido_lanca_erro PASSED [100%]

================================ tests coverage ================================
_______________ coverage: platform darwin, python 3.15.2-final-0 _______________

Name                            Stmts   Miss Branch BrPart  Cover   Missing
---------------------------------------------------------------------------
src/__init__.py                     0      0      0      0   100%
src/calculadora_emprestimo.py      34      0     16      0   100%
---------------------------------------------------------------------------
TOTAL                              34      0     16      0   100%
============================== 25 passed in 0.05s ==============================
```

O total de ramos caiu de 22 para 16 porque a cadeia `if/elif/else` de perfis e a checagem duplicada de perfil deixaram de existir — há menos decisões no código, todas cobertas.

---

## 4. Comparativo Antes × Depois

### 4.1 Pylint

| Escopo | Nota antes | Nota depois | Apontamentos antes | Apontamentos depois |
| :--- | :---: | :---: | :---: | :---: |
| `pylint src` | 8.12/10 | **10.00/10** | 6 | **0** |
| `pylint src tests` | 7.70/10 | **10.00/10** | 34 | **0** |

### 4.2 Complexidade ciclomática (radon)

| Bloco | Antes | Depois |
| :--- | :---: | :---: |
| `CalculadoraEmprestimo` (classe) | B (8) | **A (5)** |
| `CalculadoraEmprestimo.validar_emprestimo` | B (8) | **A (5)** |
| `CalculadoraEmprestimo.calcular_multa` | A (5) | **A (4)** |
| `CalculadoraEmprestimo._obter_regra_perfil` | — | **A (3)** |
| `EmprestimoRecusadoError` | A (1) | **A (1)** |

### 4.3 Testes e cobertura

| Métrica | Antes | Depois |
| :--- | :---: | :---: |
| Testes passando | 25/25 | **25/25** |
| Cobertura de linhas | 100% (32/32) | **100% (34/34)** |
| Cobertura de ramos | 100% (22/22) | **100% (16/16)** |
| Mutantes mortos (M1–M3 da Issue #10, reaplicados no código refatorado) | 3/3 | **3/3** |

Os mutantes da Issue #10 foram reaplicados sobre o código novo (M1: `> limite` → `>= limite`; M2: `VALOR_DIA_FAIXA_1 = 2.00`; M3: `if not possui_pendencia`) e foram detectados pelos mesmos testes (3, 5 e 5 falhas, respectivamente), confirmando que a refatoração não enfraqueceu a suíte.
