class CalculadoraEmprestimo:
    def calcular_multa(self, dias_atraso, perfil):
        if dias_atraso <= 3:
            return 0.0
        return dias_atraso * 2.50
