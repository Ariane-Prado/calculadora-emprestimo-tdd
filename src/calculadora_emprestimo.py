"""Regras de negocio da biblioteca universitaria.

Implementa a elegibilidade de emprestimo por perfil de usuario (RF01)
e o calculo de multa por atraso na devolucao (RF02).
"""

DIAS_TOLERANCIA = 3
LIMITE_DIAS_FAIXA_1 = 10
VALOR_DIA_FAIXA_1 = 2.50
VALOR_DIA_FAIXA_2 = 5.00
TETO_MULTA = 150.00

# perfil -> (limite de livros simultaneos, prazo de devolucao em dias)
REGRAS_PERFIL = {
    "GRADUACAO": (3, 15),
    "POS": (5, 30),
    "PROFESSOR": (10, 45),
}


class EmprestimoRecusadoError(Exception):
    """Lancada quando uma regra de negocio impede o emprestimo."""


class CalculadoraEmprestimo:
    """Aplica as regras de emprestimo e de multa da biblioteca."""

    def _obter_regra_perfil(self, perfil):
        """Retorna a tupla (limite, prazo) do perfil.

        Raises:
            ValueError: se o perfil for nulo ou desconhecido.
        """
        if not isinstance(perfil, str) or perfil not in REGRAS_PERFIL:
            raise ValueError("Perfil de usuário inválido.")
        return REGRAS_PERFIL[perfil]

    def validar_emprestimo(self, perfil, livros_atuais, livros_solicitados, possui_pendencia):
        """Valida um pedido de emprestimo e retorna o prazo de devolucao em dias.

        Raises:
            ValueError: se o perfil for invalido, livros_atuais for negativo
                ou livros_solicitados nao for positivo.
            EmprestimoRecusadoError: se o usuario possuir pendencia ou se o
                total de livros exceder o limite do perfil.
        """
        limite, prazo = self._obter_regra_perfil(perfil)
        if livros_atuais < 0:
            raise ValueError("Livros atuais nao pode ser negativo")
        if livros_solicitados <= 0:
            raise ValueError("Livros solicitados deve ser maior que zero")
        if possui_pendencia:
            raise EmprestimoRecusadoError("Usuario possui pendencia")
        if livros_atuais + livros_solicitados > limite:
            raise EmprestimoRecusadoError("Limite de livros excedido")
        return prazo

    def calcular_multa(self, dias_atraso, perfil):
        """Calcula a multa em reais para os dias de atraso informados.

        Ate DIAS_TOLERANCIA dias nao ha multa; ate LIMITE_DIAS_FAIXA_1 dias
        cobra-se VALOR_DIA_FAIXA_1 por dia; acima disso, cada dia excedente
        custa VALOR_DIA_FAIXA_2, limitado a TETO_MULTA.

        Raises:
            ValueError: se o perfil for invalido ou dias_atraso for negativo.
        """
        self._obter_regra_perfil(perfil)
        if dias_atraso < 0:
            raise ValueError("A quantidade de dias de atraso não pode ser negativa.")
        if dias_atraso <= DIAS_TOLERANCIA:
            return 0.0
        if dias_atraso <= LIMITE_DIAS_FAIXA_1:
            return dias_atraso * VALOR_DIA_FAIXA_1

        dias_excedentes = dias_atraso - LIMITE_DIAS_FAIXA_1
        multa = (LIMITE_DIAS_FAIXA_1 * VALOR_DIA_FAIXA_1) + (dias_excedentes * VALOR_DIA_FAIXA_2)
        return min(multa, TETO_MULTA)
