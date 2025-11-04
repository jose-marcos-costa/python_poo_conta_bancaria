# Código da Classe

class Conta:
    def __init__(self, numero, cpf, nomeTitular, saldo):       # Construtor = Certidão de nascimento da minha classe.
        self.numero = numero                                   # O atributo 'numero' da minha classe 'Conta' recebe o valor de numero
        self.cpf = cpf
        self.nomeTitular = nomeTitular
        self.saldo = saldo

    def depositar(self, valor):
        self.saldo += valor

    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo -= valor
            return True     # Não tem saldo suficiente
        else:
            return False    # Saque realizado com sucesso

# Código do Exemplo

c1 = Conta(1, 12344321, "Guanabara", 9000)  # Instanciando o objeto 'c1' a partir da classe 'Conta'
c1.depositar(500)                                                       # Chamando o metodo 'depositar(valor)'

valor_saque = 20000
resultado_saque = c1.sacar(valor_saque)
if resultado_saque:
    print(f'Saque de R$ {valor_saque} realizado com suceso!')
else:
    print(f'Saldo insuficiante para realizar o saque')
print(f'Nome do titular da conta: {c1.nomeTitular}')                    # Exibindo na tela o valor do atributo 'nomeTitular' do objeto criado 'c1'
print(f'Número da conta: {c1.numero}')
print(f'CPF do titular da conta: {c1.cpf}')
print(f'Saldo da conta: R$ {c1.saldo}')

