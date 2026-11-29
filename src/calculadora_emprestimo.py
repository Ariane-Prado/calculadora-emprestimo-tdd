class CalculadoraEmprestimo:
    def calcular_multa(self, dias_atraso, perfil):
        if dias_atraso <= 3:
            return 0.0
        if dias_atraso <= 10:
            return dias_atraso * 2.50
        dias_excedentes = dias_atraso - 10
        multa = (10 * 2.50) + (dias_excedentes * 5.00)
        return min(multa, 150.0)
