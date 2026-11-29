class EmprestimoRecusadoError(Exception):
    pass


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, possui_pendencia):
        if possui_pendencia:
            raise EmprestimoRecusadoError("Usuario possui pendencia")
        if perfil == "POS":
            return 30
        if perfil == "PROFESSOR":
            return 45
        return 15

    def calcular_multa(self, dias_atraso, perfil):
        return 0.0
