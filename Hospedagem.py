import psycopg2
from faker import Faker
import random
from datetime import timedelta

# Config do banco
conn = psycopg2.connect(
    dbname="hospedagem_db",
    user="postgres",   # troque pelo seu usuário
    password="1234",  # troque pela sua senha
    host="localhost",
    port="5432"
)
cur = conn.cursor()
fake = Faker("pt_BR")

# Inserir clientes
for _ in range(50):
    cur.execute("""
        INSERT INTO clientes (nome, email)
        VALUES (%s, %s)
    """, (fake.name(), fake.email()))

# Inserir apartamentos
cartegorias = ["Standard", "Luxo", "Master", "Suíte Presidencial"]
for i in range(1, 21):  # 20 apartamentos
    cur.execute("""
        INSERT INTO apartamentos (numero, categoria)
        VALUES (%s, %s)
    """, (i, random.choice(cartegorias)))

# Inserir hospedagens
for _ in range(200):
    id_cliente = random.randint(1, 50)
    id_apartamento = random.randint(1, 20)
    checkin = fake.date_between(start_date="-1y", end_date="today")
    checkout = checkin + timedelta(days=random.randint(1, 10))
    valor_total = round(random.uniform(200, 3000), 2)

    cur.execute("""
        INSERT INTO hospedagens (id_cliente, id_apartamento, data_checkin, data_checkout, valor_total)
        VALUES (%s, %s, %s, %s, %s)
    """, (id_cliente, id_apartamento, checkin, checkout, valor_total))

conn.commit()
cur.close()
conn.close()
print("✅ Dados inseridos com sucesso!")