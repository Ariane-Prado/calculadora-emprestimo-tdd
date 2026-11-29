# Calculadora de Empréstimo — TDD

Módulo de regras de negócio (`CalculadoraEmprestimo`) para um sistema de biblioteca universitária, desenvolvido com **TDD (Test-Driven Development)**, análise de cobertura, testes de mutação e análise estática.

## Estrutura do projeto

```text
calculadora-emprestimo-tdd/
├── src/
│   ├── __init__.py
│   └── calculadora_emprestimo.py
├── tests/
│   ├── __init__.py
│   ├── test_rf01_elegibilidade.py   # RF01 (RafaellPaivaGit)
│   └── test_rf02_multa.py           # RF02 (Ariane-Prado)
├── pytest.ini
├── requirements.txt
└── README.md
```

## Contrato combinado da classe `CalculadoraEmprestimo`

Para facilitar o desenvolvimento paralelo em dupla sem conflitos:

- **Perfis válidos:** `"GRADUACAO"`, `"POS"`, `"PROFESSOR"`
- **RF01 — Elegibilidade e prazo:**
  - `validar_emprestimo(perfil, livros_atuais, livros_solicitados, possui_pendencia) -> int` (retorna o prazo em dias: `15`, `30` ou `45`)
  - Recusa por pendência ou limite lança `EmprestimoRecusadoError`
  - Entradas inválidas lançam `ValueError`
- **RF02 — Cálculo de multa por atraso:**
  - `calcular_multa(dias_atraso, perfil) -> float`
  - Entradas inválidas lançam `ValueError`

## Configuração do ambiente

```bash
python -m venv venv
```

Ative o ambiente virtual:

- **Windows (PowerShell):**
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Linux / macOS:**
  ```bash
  source venv/bin/activate
  ```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Comandos úteis

### Executar a suíte de testes

```bash
pytest -v
```

### Cobertura de código (linhas e ramos)

```bash
pytest --cov=src --cov-branch --cov-report=html --cov-report=term-missing
```

### Análise estática e complexidade ciclomática

```bash
pylint src
radon cc src -s
```
