from CarroPasseio import CarroPasseio
from CaminhaoCarga import CaminhaoCarga

if __name__ == "__main__":
    print("\n --- Carro de Passeio ---")
    carro = CarroPasseio("Toyota", "Corolla", 2017, "2FTRX18W1XCA12345", "Prata", 56000, 4, "Gasolina")
    carro.exibir_informacoes(detalhado=False)
    carro.exibir_informacoes(detalhado=True)
    carro.registrar_manutencao("Troca de óleo", 200)
    carro.calcular_depreciacao(5, taxa_extra=0.07)

    print("\n --- Caminhão de Carga ---")
    caminhao = CaminhaoCarga("Volvo", "FH-500", 2025, "1HGCM82633A004352", "Branco", 220000, 30, 6)
    caminhao.exibir_informacoes(detalhado=False)
    caminhao.exibir_informacoes(detalhado=True)
    caminhao.registrar_manutencao("Revisão geral", 1700)
    caminhao.registrar_vistoria("Verificação de pneus", 20)