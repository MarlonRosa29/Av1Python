Classe Base: Veiculo.py Representa características comuns de qualquer veículo

Atributos:

marca: Marca do veículo
modelo: Modelo do veículo
ano_fabricacao: Ano de fabricação
chassi: Código do chassi
cor: Cor do veículo
quilometragem: Quilometragem atual

---------------------------------------------------------------------------------------------

Métodos:

registrar_manutencao: Registra uma manutenção informando o tipo e o custo
exibir_informacoes: Exibe informações do veículo
detalhado=False: Mostra apenas marca, modelo e quilometragem
detalhado=True: Mostra todos os atributos
Subclasse: CarroPasseio Representa carros de passeio e herda do Veiculo.py

---------------------------------------------------------------------------------------------

Atributos adicionais:

numero_portas: Número de portas
tipo_combustivel: Tipo de combustível (Ex: Gasolina, Etanol)
Métodos adicionais:

calcular_depreciacao: Calcula a depreciação considerando os anos de uso e uma taxa extra
exibir_informacoes: Sobrescreve o método da superclasse, incluindo os atributos específicos
Subclasse: CaminhaoCarga.py Representa caminhões de carga e herda do Veiculo.py

---------------------------------------------------------------------------------------------

Atributos adicionais:

capacidade_toneladas: Capacidade máxima de carga em toneladas
eixos: Número de eixos

---------------------------------------------------------------------------------------------

Métodos adicionais:

registrar_vistoria: Registra uma vistoria informando o motivo e opcionalmente o valor da multa
exibir_informacoes: Sobrescreve o método da superclasse, incluindo os atributos específicos
detalhado=False: Mostra apenas marca, modelo e quilometragem
detalhado=True: Mostra todos os atributos

---------------------------------------------------------------------------------------------

Subclasse: CarroPasseio Representa carros de passeio e herda do Veiculo.py

Atributos adicionais:

numero_portas: Número de portas
tipo_combustivel: Tipo de combustível (Ex: Gasolina, Etanol)
Métodos adicionais:

calcular_depreciacao: Calcula a depreciação considerando os anos de uso e uma taxa extra
exibir_informacoes: Sobrescreve o método da superclasse, incluindo os atributos específicos

---------------------------------------------------------------------------------------------

Subclasse: CaminhaoCarga.py Representa caminhões de carga e herda do Veiculo.py

Atributos adicionais:

capacidade_toneladas: Capacidade máxima de carga em toneladas
eixos: Número de eixos
Métodos adicionais:

registrar_vistoria: Registra uma vistoria informando o motivo e opcionalmente o valor da multa
exibir_informacoes: Sobrescreve o método da superclasse, incluindo os atributos específicos
