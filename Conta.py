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

    def gerar_extrato(self):
        print(f'Numero: {self.numero}\nCPF: {self.cpf}\nNome: {self.nomeTitular}\nSaldo: R$ {self.saldo}')

    def transfereValor(self, contaDestino, valor):
        if self.saldo < valor:
            return  ("Não existe saldo suficiente")
        else:
            contaDestino.depositar(valor)
            self.saldo -= valor
            return ("Transferência Realizada")


# Código do Exemplo - Exibindo atributos de um objeto na tela e alterando os valores do atributo saldo

c1 = Conta(1, 12344321, "Guanabara", 9000)  # Instanciando o objeto 'c1' a partir da classe 'Conta'
c1.depositar(500)                                                       # Chamando o metodo 'depositar(valor)'

valor_saque = 300
resultado_saque = c1.sacar(valor_saque)
if resultado_saque:
    print(f'Saque de R$ {valor_saque} realizado com suceso!')
else:
    print(f'Saldo insuficiante para realizar o saque')

c1.gerar_extrato()

# Código do Exemplo 2 - Verificando se objetos criados (instanciados) são iguais e usando métodos entre os dois objetos

print("-=" * 40)
conta1 = Conta(123, 8888888, "Maria", 0)
conta2 = Conta(124, 9999999, "Pedro", 500)

if conta1 == conta2:
    print(f'São iguais')
else:
    print(f'São diferentes')

print("-=" * 40)
print(conta2.transfereValor(conta1, 300))
print("-=" * 40)
conta1.gerar_extrato()
print("-=" * 40)
conta2.gerar_extrato()