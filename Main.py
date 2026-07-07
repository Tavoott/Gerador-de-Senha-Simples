import string
import secrets

def gerar_senha(comprimento=12):
    caracteres = string.ascii_letters + string.digits + string.punctuation

    senha = ''.join(secrets.choice(caracteres) for _ in range(comprimento))
    return senha

nova_senha = gerar_senha(16)
print(f"Sua senha segura gerada é: {nova_senha}")