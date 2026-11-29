"""Testes do RF02: calculo de multa por atraso."""

import pytest
from src.calculadora_emprestimo import CalculadoraEmprestimo


def test_multa_zero_com_0_dias():
    """Devolucao sem atraso nao gera multa."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 0

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 0.0


def test_multa_zero_com_3_dias():
    """Atraso dentro da tolerancia de 3 dias nao gera multa."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 3

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 0.0


def test_multa_com_4_dias_de_atraso():
    """Primeiro dia apos a tolerancia cobra R$ 2,50 por dia."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 4

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 10.0


def test_multa_com_10_dias_de_atraso():
    """Ultimo dia da primeira faixa cobra R$ 2,50 por dia."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 10

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "POS")

    # Assert
    assert resultado == 25.0


def test_multa_com_11_dias_de_atraso():
    """Dias acima de 10 custam R$ 5,00 cada."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 11

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "PROFESSOR")

    # Assert
    assert resultado == 30.0


def test_multa_com_34_dias_antes_do_teto():
    """Multa logo abaixo do teto e calculada integralmente."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 34

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 145.0


def test_multa_atinge_teto_exato_com_35_dias():
    """Com 35 dias a multa atinge exatamente o teto de R$ 150,00."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 35

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "GRADUACAO")

    # Assert
    assert resultado == 150.0


def test_multa_respeita_teto_com_36_dias():
    """Acima de 35 dias a multa fica limitada ao teto."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 36

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "POS")

    # Assert
    assert resultado == 150.0


def test_multa_respeita_teto_com_atraso_muito_alto():
    """Atraso muito alto continua limitado ao teto."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 100

    # Act
    resultado = calculadora.calcular_multa(dias_atraso, "PROFESSOR")

    # Assert
    assert resultado == 150.0


def test_multa_dias_negativos_lanca_erro():
    """Dias de atraso negativos sao entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = -1

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso, "GRADUACAO")


def test_multa_perfil_nulo_lanca_erro():
    """Perfil nulo e entrada invalida no calculo de multa."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 5

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso, None)


def test_multa_perfil_desconhecido_lanca_erro():
    """Perfil desconhecido e entrada invalida no calculo de multa."""
    # Arrange
    calculadora = CalculadoraEmprestimo()
    dias_atraso = 5

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.calcular_multa(dias_atraso, "VISITANTE")
