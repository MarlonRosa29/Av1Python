from Veiculo import Veiculo

class CarroPasseio(Veiculo):
    def __init__(self, marca, modelo, ano_fabricacao, chassi, cor, quilometragem, numero_portas, tipo_combustivel):
        super().__init__(marca, modelo, ano_fabricacao, chassi, cor, quilometragem)
        self.numero_portas = numero_portas
        self.tipo_combustivel = tipo_combustivel

    def calcular_depreciacao(self, anos_uso, taxa_extra):
        depreciacao = taxa_extra * anos_uso
        print(f"O carro de passeio sofreu depreciação de {depreciacao*100:.1f}% após {anos_uso} anos.")

    def exibir_informacoes(self, detalhado=False):
        super().exibir_informacoes(detalhado)
        if detalhado:
            print(f"Número de Portas: {self.numero_portas}")
            print(f"Tipo de Combustível: {self.tipo_combustivel}")