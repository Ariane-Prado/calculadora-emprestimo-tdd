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
