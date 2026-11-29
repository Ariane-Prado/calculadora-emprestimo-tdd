# Relatório de Cobertura de Código e Análise de Mutantes

Evidências geradas após a integração de **RF01** e **RF02** na branch `main` (commit `2146f08`), com todos os **25 testes unitários passando**.

---

## 1. Cobertura de Código — Linhas e Ramos (Issue #9)

Comando executado:

```bash
pytest -v --cov=src --cov-branch --cov-report=html --cov-report=term-missing
```

### Resultado obtido

| Arquivo | Instruções (Stmts) | Não executadas (Miss) | Ramos (Branch) | Ramos parciais (BrPart) | Cobertura Total |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `src/__init__.py` | 0 | 0 | 0 | 0 | **100%** |
| `src/calculadora_emprestimo.py` | 32 | 0 | 22 | 0 | **100%** |
| **TOTAL** | **32** | **0** | **22** | **0** | **100%** |

- **Cobertura de instruções (linhas):** **100%** (`32/32`)
- **Cobertura de ramos (decisões):** **100%** (`22/22`) — acima do mínimo exigido ($\ge 90\%$), sem necessidade de testes complementares.
- Relatório visual HTML gerado em `htmlcov/index.html` para captura de telas do relatório técnico em PDF.

---

## 2. Análise de Mutantes — 3 Mutações Manuais (Issue #10)

Cada mutante foi inserido manualmente **um por vez** em `src/calculadora_emprestimo.py`, testado com `pytest -v` e **revertido** ao estado original logo após a execução.

| ID | Local | Mutação Inserida | Testes que Detectaram | Resultado | Ajuste Necessário |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **M1** | `validar_emprestimo` (linha 21) | Operador relacional `<=` alterado para `<` na checagem de limite (`livros_atuais + livros_solicitados < limite`) | `test_graduacao_limite_exato_3_livros_retorna_prazo_15_dias`, `test_pos_limite_exato_5_livros_retorna_prazo_30_dias`, `test_professor_limite_exato_10_livros_retorna_prazo_45_dias` (**3 falhas**) | **Morto** | Nenhum — os testes de fronteira BVA (3, 5 e 10 livros) mataram o mutante. |
| **M2** | `calcular_multa` (linhas 34 e 37) | Constante financeira `2.50` alterada para `2.00` | `test_multa_com_4_dias_de_atraso`, `test_multa_com_10_dias_de_atraso`, `test_multa_com_11_dias_de_atraso`, `test_multa_com_34_dias_antes_do_teto`, `test_multa_atinge_teto_exato_com_35_dias` (**5 falhas**) | **Morto** | Nenhum — os valores exatos nas faixas de 4–10 e 11–35 dias detectaram a alteração. |
| **M3** | `validar_emprestimo` (linha 13) | Inversão da condição lógica de pendência (`if possui_pendencia:` → `if not possui_pendencia:`) | `test_graduacao_limite_inferior_retorna_prazo_15_dias`, `test_graduacao_limite_exato_3_livros_retorna_prazo_15_dias`, `test_pos_limite_exato_5_livros_retorna_prazo_30_dias`, `test_professor_limite_exato_10_livros_retorna_prazo_45_dias`, `test_usuario_com_pendencia_lanca_emprestimo_recusado` (**5 falhas**) | **Morto** | Nenhum — ambos os caminhos (`True` e `False`) de `possui_pendencia` estão validados. |

### Taxa de Mutação (Mutation Score)
- **Mutantes inseridos:** 3
- **Mutantes mortos:** 3 (**100%**)
- **Mutantes sobreviventes:** 0
- **Reversão verificada:** após reverter todas as mutações, `git status` está limpo e os **25 testes** voltaram a passar (`25 passed`).
