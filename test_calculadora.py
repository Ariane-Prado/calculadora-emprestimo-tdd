import pytest
import calculadora

def test_multa_zero_com_0_dias():
    dias = 0
    resultado = calculadora.calcular_multa(dias, "GRADUACAO")
    assert resultado == 0


def test_multa_zero_com_3_dias():
    dias = 3
    resultado = calculadora.calcular_multa(dias, "GRADUACAO")
    assert resultado == 0