class Funcionarios:
    def __init__(self, nome, salario_base):
        self.nome = nome
        self.salario_base = salario_base

    def calcular_salario(self):
        print("Salário base dos funcionário")

class Gerente(Funcionarios):
    def __init__(self, nome, salario_base, bonus):
        super().__init__(nome, salario_base)
        self.bonus = bonus

    def calcular_salario(self):
        salario_ajustado = self.salario_base + self.bonus
        return salario_ajustado

class Desenvolvedor(Funcionarios):
    def __init__(self, nome, salario_base, horas_extras, valor_hora):
        super().__init__(nome, salario_base)
        self.horas_extras = horas_extras
        self.valor_hora = valor_hora
        
    def calcular_salario(self):
        salario_ajustado = self.salario_base + (self.horas_extras * self.valor_hora)
        return salario_ajustado

class Estagiario(Funcionarios):
    def __init__(self, nome, salario_base, bolsa_auxilio):
        super().__init__(nome, salario_base)
        self.bolsa_auxilio = bolsa_auxilio

    def calcular_salario(self):
        # self.salario_ajustado = salario_ajustado
        salario_ajustado = self.salario_base+self.bolsa_auxilio
        return salario_ajustado

e1 = Estagiario("João",1800,500)
g1 = Gerente("Arthur",6500,50)
d1 = Desenvolvedor("Ana",4150,5,12)

funcionarios = [e1,d1,g1]

for funcionario in funcionarios:
    print(funcionario.nome)
    print("Salário ajustado: %.2f "%funcionario.calcular_salario())
    print("")


        