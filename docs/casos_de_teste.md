# Documentação de Casos de Teste — Partição de Equivalência e Análise do Valor Limite (BVA)

Especificação dos casos de teste elaborada **exclusivamente a partir dos requisitos** do componente `CalculadoraEmprestimo` (RF01 e RF02), servindo de base para o desenvolvimento guiado por testes (TDD) e para o relatório técnico final.

---

## 1. Decisões sobre Ambiguidades da Especificação

1. **Regra progressiva de multa e ponto exato do teto (RF02):**
   - `0` a `3` dias de atraso: isenção total (`R$ 0,00`).
   - `4` a `10` dias de atraso: `2,50 × d` (contabilizando todos os dias desde o 1º dia).
   - Acima de `10` dias: `25,00 + 5,00 × (d - 10)`.
   - **Ponto exato do teto (`R$ 150,00`):** `25 + 5 × (d - 10) = 150` → **`d = 35` dias**. A partir de 35 dias, a multa é limitada a `R$ 150,00`.
2. **Solicitação de `0` livros (RF01):**
   - Considerada **inválida** (`ValueError`), pois um novo empréstimo exige `livros_solicitados >= 1`.
   - Já `livros_atuais == 0` é **válido** (usuário sem livros emprestados no momento).
3. **Papel do `perfil` no cálculo da multa (RF02):**
   - A especificação não define tarifas diferentes por perfil; portanto, o parâmetro `perfil` é **validado** (lança `ValueError` se nulo ou desconhecido), mas **não altera** o valor final da multa.
4. **Precedência de validações (RF01):**
   - Validações de entrada inválida (`ValueError`) são executadas **antes** das regras de recusa de negócio (`EmprestimoRecusadoError`).

---

## 2. Partição de Equivalência (PE)

### 2.1 RF01 — Elegibilidade e Prazo de Empréstimo *(Responsável: `@RafaellPaivaGit`)*

| Código | Entrada | Tipo | Classe de Equivalência | Comportamento Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **PE-P1** | `perfil` | Válida | `"GRADUACAO"` | Limite 3 livros · Prazo 15 dias |
| **PE-P2** | `perfil` | Válida | `"POS"` | Limite 5 livros · Prazo 30 dias |
| **PE-P3** | `perfil` | Válida | `"PROFESSOR"` | Limite 10 livros · Prazo 45 dias |
| **PE-P4** | `perfil` | Inválida | `None` (nulo) | Lança `ValueError` |
| **PE-P5** | `perfil` | Inválida | String desconhecida/vazia (ex.: `"EXTERNO"`, `""`) | Lança `ValueError` |
| **PE-D1** | `possui_pendencia` | Válida | `False` (sem pendências/atrasos) | Segue validação de limite |
| **PE-D2** | `possui_pendencia` | Válida (recusa) | `True` (com multa pendente ou atraso) | Lança `EmprestimoRecusadoError` |
| **PE-L1** | `livros_atuais` | Inválida | `livros_atuais < 0` | Lança `ValueError` |
| **PE-L2** | `livros_solicitados` | Inválida | `livros_solicitados <= 0` | Lança `ValueError` |
| **PE-L3** | `livros_atuais + livros_solicitados` | Válida | `1 <= total <= limite_perfil` (3 / 5 / 10) | Aprova e retorna prazo (15 / 30 / 45) |
| **PE-L4** | `livros_atuais + livros_solicitados` | Válida (recusa) | `total > limite_perfil` | Lança `EmprestimoRecusadoError` |

### 2.2 RF02 — Cálculo de Multa por Atraso *(Responsável: `@Ariane-Prado`)*

| Código | Entrada | Tipo | Classe de Equivalência | Comportamento Esperado |
| :--- | :--- | :--- | :--- | :--- |
| **PE-P1..P3** | `perfil` | Válida | `{"GRADUACAO", "POS", "PROFESSOR"}` | Perfil aceito (não altera tarifa) |
| **PE-P4..P5** | `perfil` | Inválida | `None` ou perfil desconhecido | Lança `ValueError` |
| **PE-A1** | `dias_atraso` | Inválida | `dias_atraso < 0` | Lança `ValueError` |
| **PE-A2** | `dias_atraso` | Válida | `0 <= dias_atraso <= 3` (tolerância) | Retorna `R$ 0,00` |
| **PE-A3** | `dias_atraso` | Válida | `4 <= dias_atraso <= 10` (faixa 1) | Retorna `2,50 × dias_atraso` |
| **PE-A4** | `dias_atraso` | Válida | `11 <= dias_atraso <= 34` (faixa 2) | Retorna `25,00 + 5,00 × (dias_atraso - 10)` |
| **PE-A5** | `dias_atraso` | Válida | `dias_atraso >= 35` (teto máximo) | Retorna `R$ 150,00` |

---

## 3. Análise do Valor Limite (BVA) e Tabela de Casos de Teste

### 3.1 Casos de Teste — RF01 (`validar_emprestimo`)

| ID | Entrada | Classe / Limite | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| **CT01** | `perfil="GRADUACAO", atuais=0, solicitados=1, pendencia=False` | BVA: limite inferior válido (total = 1) / PE-P1, PE-L3 | Retorna `15` |
| **CT02** | `perfil="GRADUACAO", atuais=2, solicitados=1, pendencia=False` | BVA: limite exato Graduação (total = 3) / PE-L3 | Retorna `15` |
| **CT03** | `perfil="GRADUACAO", atuais=3, solicitados=1, pendencia=False` | BVA: acima do limite Graduação (total = 4) / PE-L4 | Lança `EmprestimoRecusadoError` |
| **CT04** | `perfil="POS", atuais=3, solicitados=2, pendencia=False` | BVA: limite exato Pós-Graduação (total = 5) / PE-P2, PE-L3 | Retorna `30` |
| **CT05** | `perfil="POS", atuais=4, solicitados=2, pendencia=False` | BVA: acima do limite Pós-Graduação (total = 6) / PE-L4 | Lança `EmprestimoRecusadoError` |
| **CT06** | `perfil="PROFESSOR", atuais=6, solicitados=4, pendencia=False` | BVA: limite exato Professor (total = 10) / PE-P3, PE-L3 | Retorna `45` |
| **CT07** | `perfil="PROFESSOR", atuais=10, solicitados=1, pendencia=False` | BVA: acima do limite Professor (total = 11) / PE-L4 | Lança `EmprestimoRecusadoError` |
| **CT08** | `perfil="GRADUACAO", atuais=0, solicitados=1, pendencia=True` | PE-D2: usuário com pendência financeira/atraso | Lança `EmprestimoRecusadoError` |
| **CT09** | `perfil="GRADUACAO", atuais=-1, solicitados=1, pendencia=False` | BVA / PE-L1: `livros_atuais = -1` (fronteira inválida) | Lança `ValueError` |
| **CT10** | `perfil="GRADUACAO", atuais=0, solicitados=0, pendencia=False` | BVA / PE-L2: `livros_solicitados = 0` (fronteira inválida) | Lança `ValueError` |
| **CT11** | `perfil="POS", atuais=1, solicitados=-2, pendencia=False` | PE-L2: `livros_solicitados < 0` (inválido) | Lança `ValueError` |
| **CT12** | `perfil=None, atuais=0, solicitados=1, pendencia=False` | PE-P4: perfil nulo (inválido) | Lança `ValueError` |
| **CT13** | `perfil="EXTERNO", atuais=0, solicitados=1, pendencia=False` | PE-P5: perfil desconhecido (inválido) | Lança `ValueError` |

### 3.2 Casos de Teste — RF02 (`calcular_multa`)

| ID | Entrada | Classe / Limite | Resultado Esperado |
| :--- | :--- | :--- | :--- |
| **CT14** | `dias_atraso=-1, perfil="GRADUACAO"` | BVA / PE-A1: fronteira negativa (`-1`) | Lança `ValueError` |
| **CT15** | `dias_atraso=0, perfil="GRADUACAO"` | BVA / PE-A2: início da isenção (`0`) | Retorna `0.0` (`R$ 0,00`) |
| **CT16** | `dias_atraso=3, perfil="GRADUACAO"` | BVA / PE-A2: fim da isenção (`3`) | Retorna `0.0` (`R$ 0,00`) |
| **CT17** | `dias_atraso=4, perfil="GRADUACAO"` | BVA / PE-A3: início da faixa 1 (`4`) | Retorna `10.0` (`R$ 10,00`) |
| **CT18** | `dias_atraso=10, perfil="POS"` | BVA / PE-A3: fim da faixa 1 (`10`) | Retorna `25.0` (`R$ 25,00`) |
| **CT19** | `dias_atraso=11, perfil="PROFESSOR"` | BVA / PE-A4: início da faixa 2 (`11`) | Retorna `30.0` (`R$ 30,00`) |
| **CT20** | `dias_atraso=34, perfil="GRADUACAO"` | BVA / PE-A4: 1 dia antes do teto (`34`) | Retorna `145.0` (`R$ 145,00`) |
| **CT21** | `dias_atraso=35, perfil="GRADUACAO"` | BVA / PE-A5: ponto exato do teto (`35`) | Retorna `150.0` (`R$ 150,00`) |
| **CT22** | `dias_atraso=36, perfil="POS"` | BVA / PE-A5: 1 dia acima do teto (`36`) | Retorna `150.0` (`R$ 150,00`) |
| **CT23** | `dias_atraso=100, perfil="PROFESSOR"` | PE-A5: atraso muito alto no teto (`100`) | Retorna `150.0` (`R$ 150,00`) |
| **CT24** | `dias_atraso=5, perfil=None` | PE-P4: perfil nulo (inválido) | Lança `ValueError` |
| **CT25** | `dias_atraso=5, perfil="VISITANTE"` | PE-P5: perfil desconhecido (inválido) | Lança `ValueError` |
