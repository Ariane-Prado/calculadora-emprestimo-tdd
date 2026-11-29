from src.calculadora_emprestimo import CalculadoraEmprestimo


def test_multa_zero_com_0_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 0

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 0.0


def test_multa_zero_com_3_dias():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 3

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 0.0


def test_multa_com_4_dias_de_atraso():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 4

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 10.0


def test_multa_com_10_dias_de_atraso():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 10

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "POS")

    # Assert
    assert resultado == 25.0


def test_multa_com_11_dias_de_atraso():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 11

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "PROFESSOR")

    # Assert
    assert resultado == 30.0


def test_multa_com_34_dias_antes_do_teto():
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 34

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 145.0
