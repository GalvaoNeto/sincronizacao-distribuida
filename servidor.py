import threading
import time
import queue

class Servidor:
    def __init__(self):
        self.mensagens_recebidas = []
        self.lock = threading.Lock()
        self.fila_requisicoes = []
        self.recurso_ocupado = False
        
    def receber_mensagem(self, mensagem):
        """Recebe mensagem de um cliente"""
        with self.lock:
            self.mensagens_recebidas.append(mensagem)
            print(f"[SERVIDOR] Mensagem recebida do Cliente {mensagem['id']}")
            print(f"           Hora local do cliente: {mensagem['hora_local']:.4f}")
            print(f"           Timestamp de envio: {mensagem['timestamp_envio']:.4f}")
            
    def sincronizar_clocks(self):
        """Calcula a média das horas e ajusta os clocks (Algoritmo de Berkeley)"""
        print("\n" + "="*50)
        print("🔧 SINCRONIZANDO CLOCKS (Algoritmo de Berkeley)")
        print("="*50)
        
        # Pega hora local do servidor
        hora_servidor = time.time()
        print(f"Hora local do servidor: {hora_servidor:.4f}")
        
        # Coleta todas as horas dos clientes
        horas_clientes = [msg['hora_local'] for msg in self.mensagens_recebidas]
        print(f"Horas dos clientes: {[f'{h:.4f}' for h in horas_clientes]}")
        
        # Calcula a média
        todas_horas = horas_clientes + [hora_servidor]
        media = sum(todas_horas) / len(todas_horas)
        print(f"Média calculada: {media:.4f}")
        
        # Calcula ajustes
        print("\n📊 AJUSTES NECESSÁRIOS:")
        ajuste_servidor = media - hora_servidor
        print(f"  Servidor: {ajuste_servidor:+.4f} segundos")
        
        for i, msg in enumerate(self.mensagens_recebidas, 1):
            ajuste = media - msg['hora_local']
            msg['ajuste'] = ajuste
            print(f"  Cliente {msg['id']}: {ajuste:+.4f} segundos")
            
        return media
    
    def ordenar_eventos(self, media):
        """Ordena os eventos baseado no timestamp ajustado"""
        print("\n" + "="*50)
        print("📅 ORDENANDO EVENTOS (Clock Lógico)")
        print("="*50)
        
        for msg in self.mensagens_recebidas:
            # Ajusta o timestamp de envio
            msg['timestamp_ajustado'] = msg['timestamp_envio'] + msg['ajuste']
            print(f"Cliente {msg['id']}: timestamp original={msg['timestamp_envio']:.4f} "
                  f"→ ajustado={msg['timestamp_ajustado']:.4f}")
        
        # Ordena por timestamp ajustado
        ordenados = sorted(self.mensagens_recebidas, 
                          key=lambda x: x['timestamp_ajustado'])
        
        print("\n" + "="*50)
        print("🎯 ORDEM DE ACESSO AO RECURSO")
        print("="*50)
        
        for i, msg in enumerate(ordenados, 1):
            print(f"{i}º processo a acessar: Cliente {msg['id']} "
                  f"(timestamp: {msg['timestamp_ajustado']:.4f})")
            
        return ordenados
    
    def gerenciar_recurso(self, ordenados):
        """Gerencia o acesso ao recurso compartilhado (Exclusão Mútua)"""
        print("\n" + "="*50)
        print("🔒 GERENCIANDO EXCLUSÃO MÚTUA")
        print("="*50)
        
        for processo in ordenados:
            print(f"\n📌 Cliente {processo['id']} solicitando acesso ao recurso...")
            
            # Protocolo de entrada
            if not self.recurso_ocupado:
                self.recurso_ocupado = True
                print(f"   ✅ Permissão concedida ao Cliente {processo['id']}")
                print(f"   ⚙️  Cliente {processo['id']} usando o recurso...")
                time.sleep(0.5)  # Simula uso do recurso (delay pequeno só pra demonstração)
                print(f"   🔓 Cliente {processo['id']} liberou o recurso")
                self.recurso_ocupado = False
            else:
                print(f"   ❌ Recurso ocupado! Cliente {processo['id']} aguardando...")
                self.fila_requisicoes.append(processo['id'])

# Criar e iniciar o servidor
if __name__ == "__main__":
    servidor = Servidor()
    print("🚀 Servidor iniciado!")
    print("Aguardando conexões dos clientes...\n")
