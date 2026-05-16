import threading
import time
from servidor import Servidor
from cliente import criar_e_enviar_cliente

def main():
    print("="*60)
    print("🔷 SISTEMA DE SINCRONIZAÇÃO DISTRIBUÍDA 🔷")
    print("="*60)
    print("\n📌 Algoritmo: Clock Lógico + Exclusão Mútua")
    print("📌 Sem delays artificiais (apenas ordenação lógica)")
    print("\n" + "="*60)
    
    # 1. Criar o servidor
    print("\n[1] Inicializando servidor...")
    servidor = Servidor()
    
    # 2. Criar e enviar mensagens dos 3 clientes (simultaneamente)
    print("\n[2] Clientes enviando mensagens...\n")
    
    threads_clientes = []
    for i in range(1, 4):
        # Cada cliente roda em uma thread separada
        t = threading.Thread(target=criar_e_enviar_cliente, args=(i, servidor))
        threads_clientes.append(t)
        t.start()
        time.sleep(0.1)  # Delay MÍNIMO apenas para mostrar ordem, NÃO é necessário para o algoritmo
    
    # Aguarda todos os clientes terminarem
    for t in threads_clientes:
        t.join()
    
    # 3. Sincronizar clocks (Algoritmo de Berkeley)
    print("\n[3] Sincronizando clocks...")
    media = servidor.sincronizar_clocks()
    
    # 4. Ordenar eventos baseado no clock lógico
    print("\n[4] Ordenando eventos...")
    ordem_acesso = servidor.ordenar_eventos(media)
    
    # 5. Gerenciar acesso ao recurso com exclusão mútua
    print("\n[5] Gerenciando acesso ao recurso compartilhado...")
    servidor.gerenciar_recurso(ordem_acesso)
    
    # 6. Relatório final
    print("\n" + "="*60)
    print("📊 RELATÓRIO FINAL")
    print("="*60)
    print("\n✅ Sincronização concluída com sucesso!")
    print("✅ Algoritmo utilizado: Clock Lógico de Lamport + Berkeley")
    print("✅ Exclusão mútua garantida pelo servidor central")
    
    print("\n🎯 ORDEM DEFINITIVA DE ACESSO:")
    for i, msg in enumerate(ordem_acesso, 1):
        print(f"   {i}º: Cliente {msg['id']}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    main()