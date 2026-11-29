from src.calculadora_emprestimo import CalculadoraEmprestimo


def test_graduacao_limite_inferior_retorna_prazo_15_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("GRADUACAO", 0, 1, False)

    # Assert
    assert resultado == 15


def test_graduacao_limite_exato_3_livros_retorna_prazo_15_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("GRADUACAO", 2, 1, False)

    # Assert
    assert resultado == 15


def test_pos_limite_exato_5_livros_retorna_prazo_30_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("POS", 3, 2, False)

    # Assert
    assert resultado == 30


def test_professor_limite_exato_10_livros_retorna_prazo_45_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("PROFESSOR", 6, 4, False)

    # Assert
    assert resultado == 45
