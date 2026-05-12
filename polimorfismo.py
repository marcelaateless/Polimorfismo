class Animal:
    def __init__(self, nome, idade):
        self.__nome = nome
        self.__idade = idade

    def emitirSom(self):
        print("Emitindo som")

class Cachorro(Animal):
    def __init__(self, nome, idade, cor):
        super().__init__(nome, idade)
        self.__cor = cor

    def emitirSom(self):
        print("AU AU")

class Gato(Animal):
    def __init__(self, nome, idade, peso):
        super().__init__(nome, idade)
        self.__peso = peso

    def emitirSom(self):
        print("MIAUUUU")
a1 = Animal("Max", 1 )
c1 = Cachorro("Spike", 2, "Rajado")
g1 = Gato("Lulu", 2 , 2)

a1.emitirSom()
c1.emitirSom()
g1.emitirSom()