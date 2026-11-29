"""Testes do RF01: elegibilidade de emprestimo por perfil."""

import pytest

from src.calculadora_emprestimo import CalculadoraEmprestimo, EmprestimoRecusadoError


def test_graduacao_limite_inferior_retorna_prazo_15_dias():
    """Graduacao sem livros pedindo 1 recebe prazo de 15 dias."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("GRADUACAO", 0, 1, False)

    # Assert
    assert resultado == 15


def test_graduacao_limite_exato_3_livros_retorna_prazo_15_dias():
    """Graduacao atingindo exatamente 3 livros recebe prazo de 15 dias."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("GRADUACAO", 2, 1, False)

    # Assert
    assert resultado == 15


def test_pos_limite_exato_5_livros_retorna_prazo_30_dias():
    """Pos atingindo exatamente 5 livros recebe prazo de 30 dias."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("POS", 3, 2, False)

    # Assert
    assert resultado == 30


def test_professor_limite_exato_10_livros_retorna_prazo_45_dias():
    """Professor atingindo exatamente 10 livros recebe prazo de 45 dias."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act
    resultado = calculadora.validar_emprestimo("PROFESSOR", 6, 4, False)

    # Assert
    assert resultado == 45


def test_usuario_com_pendencia_lanca_emprestimo_recusado():
    """Usuario com pendencia tem o emprestimo recusado."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(EmprestimoRecusadoError):
        calculadora.validar_emprestimo("GRADUACAO", 0, 1, True)


def test_graduacao_acima_do_limite_4_livros_lanca_emprestimo_recusado():
    """Graduacao com 4 livros excede o limite e e recusada."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(EmprestimoRecusadoError):
        calculadora.validar_emprestimo("GRADUACAO", 3, 1, False)


def test_pos_acima_do_limite_6_livros_lanca_emprestimo_recusado():
    """Pos com 6 livros excede o limite e e recusada."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(EmprestimoRecusadoError):
        calculadora.validar_emprestimo("POS", 4, 2, False)


def test_professor_acima_do_limite_11_livros_lanca_emprestimo_recusado():
    """Professor com 11 livros excede o limite e e recusado."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(EmprestimoRecusadoError):
        calculadora.validar_emprestimo("PROFESSOR", 10, 1, False)


def test_livros_atuais_negativo_lanca_value_error():
    """Quantidade negativa de livros atuais e entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo("GRADUACAO", -1, 1, False)


def test_livros_solicitados_zero_lanca_value_error():
    """Solicitar zero livros e entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo("GRADUACAO", 0, 0, False)


def test_livros_solicitados_negativo_lanca_value_error():
    """Solicitar quantidade negativa de livros e entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo("POS", 1, -2, False)


def test_perfil_nulo_lanca_value_error():
    """Perfil nulo e entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo(None, 0, 1, False)


def test_perfil_desconhecido_lanca_value_error():
    """Perfil fora da lista conhecida e entrada invalida."""
    # Arrange
    calculadora = CalculadoraEmprestimo()

    # Act & Assert
    with pytest.raises(ValueError):
        calculadora.validar_emprestimo("EXTERNO", 0, 1, False)
