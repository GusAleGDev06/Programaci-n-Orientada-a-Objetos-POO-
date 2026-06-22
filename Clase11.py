#Wallet - Billetera virtual
#User Wallet

import datetime

class Wallet:
  def __init__(self):
    self.balance = 0
    self.transactions = []

  def deposit(self, amount):
    # 1. Amount no debe ser menor que 0
    # 2. Que la Wallet este activa (no aplica)

    if amount > 0:
      self.balance += amount
      new_transacion = Transaction(amount, datetime.datetime.now())
      self.transactions.append(new_transacion)
      print("El deposito fue exitoso")
    else:
      print("El deposito no fue exitoso")

  def transfer(self, amount: float, target_wallet):
    # 1.  El monto debe ser mayor a 0
    # 2.  Amount no sea mayor que balance

    if amount <= 0:
      print("Error: el monto debe ser mayor a 0")
      return

    if amount > self.balance:
      print(f"Error: No tienes fondos suficientes, el valor a enviar es {amount} y tu balance es {self.balance}")
      return

    # 1. Modificar los saldos
    self.balance = self.balance - amount
    target_wallet.balance = target_wallet.balance + amount

    # 2. Registrar la transaccion de SALIDA
    new_transacion = Transaction(amount, datetime.datetime.now())
    self.transactions.append(new_transacion)

# PENDIENTE 1: Registrar la transaccion de ENTRADA en target_wallet
    new_transacion = Transaction(amount, datetime.datetime.now())
    target_wallet.transactions.append(new_transacion)

    print("Transferencia realizada exitosamente")

# PENDIENTE 2: Funcion para imprimir el historial de transacciones
  def print_transactions(self):
    print("\nHistorial de transacciones:")
    
    if len(self.transactions) == 0:
      print("No hay transacciones registradas.")
      return

    for transaction in self.transactions:
      print(
        f"ID: {transaction.id} | "
        f"Monto: {transaction.amount} | "
        f"Fecha: {transaction.date}"
      )

class User:
  def __init__(self, name, email):
    self.name = name
    self.email = email
    self.wallet = Wallet()


class Transaction:
  def __init__(self, amount, id):
    self.amount = amount
    self.date = datetime.datetime.now()
    self.id = id

# PENDIENTE 3: Probarlo creando 2 billeteras y 2 usuarios

user1 = User("Gustavo", "gustavo@example.com")
user2 = User("Alejandro", "alejandro@example.com")

user1.wallet.deposit(1000)
user1.wallet.deposit(500)

print(f"\nBalance inicial usuario 1: {user1.wallet.balance}")
print(f"Balance inicial usuario 2: {user2.wallet.balance}")

user1.wallet.transfer(300, user2.wallet)

print(f"\nBalance final usuario 1: {user1.wallet.balance}")
print(f"Balance final usuario 2: {user2.wallet.balance}")

print("\n- Wallet Usuario 1 -")
user1.wallet.print_transactions()

print("\n- Wallet Usuario 2 -")
user2.wallet.print_transactions()