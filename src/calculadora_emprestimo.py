class EmprestimoRecusadoError(Exception):
    pass


class CalculadoraEmprestimo:
    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, possui_pendencia):
        if perfil not in ("GRADUACAO", "POS", "PROFESSOR"):
            raise ValueError("Perfil invalido")
        if livros_atuais < 0:
            raise ValueError("Livros atuais nao pode ser negativo")
        if livros_solicitados <= 0:
            raise ValueError("Livros solicitados deve ser maior que zero")
        if possui_pendencia:
            raise EmprestimoRecusadoError("Usuario possui pendencia")
        if perfil == "POS":
            limite, prazo = 5, 30
        elif perfil == "PROFESSOR":
            limite, prazo = 10, 45
        else:
            limite, prazo = 3, 15
        if livros_atuais + livros_solicitados <= limite:
            return prazo
        raise EmprestimoRecusadoError("Limite de livros excedido")

    def calcular_multa(self, dias_atraso, perfil):
        if perfil not in ("GRADUACAO", "POS", "PROFESSOR"):
            raise ValueError("Perfil de usuário inválido.")
        if dias_atraso < 0:
            raise ValueError("A quantidade de dias de atraso não pode ser negativa.")

        if dias_atraso <= 3:
            return 0.0
        if dias_atraso <= 10:
            return dias_atraso * 2.50

        dias_excedentes = dias_atraso - 10
        multa = (10 * 2.50) + (dias_excedentes * 5.00)
        return min(multa, 150.0)
