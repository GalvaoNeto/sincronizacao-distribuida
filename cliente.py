import time
import threading

class Cliente:
    def __init__(self, id_cliente, servidor):
        self.id = id_cliente
        self.servidor = servidor
        self.hora_local = None
        self.timestamp_envio = None
        
    def enviar_mensagem(self):
        """Envia mensagem para o servidor com timestamp"""
        # Captura hora local antes de enviar
        self.hora_local = time.time()
        self.timestamp_envio = self.hora_local  # Tempo lógico inicial
        
        mensagem = {
            'id': self.id,
            'hora_local': self.hora_local,
            'timestamp_envio': self.timestamp_envio
        }
        
        print(f"[Cliente {self.id}] Enviando mensagem...")
        print(f"               Hora local: {self.hora_local:.4f}")
        print(f"               Timestamp envio: {self.timestamp_envio:.4f}")
        
        # Envia para o servidor
        self.servidor.receber_mensagem(mensagem)
        
        return mensagem

# Função para criar e enviar mensagem de um cliente
def criar_e_enviar_cliente(id_cliente, servidor):
    cliente = Cliente(id_cliente, servidor)
    cliente.enviar_mensagem()
    return cliente

if __name__ == "__main__":
    print("Este arquivo deve ser executado através do main.py")
    print("Execute: python main.py")