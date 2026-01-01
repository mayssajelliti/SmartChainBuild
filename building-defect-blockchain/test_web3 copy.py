# test_web3.py
print("1. Début...")
try:
    from web3 import Web3
    print("2. Web3 importé.")
    
    w3 = Web3(Web3.HTTPProvider("http://127.0.0.1:7545"))
    print("3. Connecté :", w3.is_connected())
    
    if w3.is_connected():
        print("4. Dernier bloc :", w3.eth.block_number)
        print("\n✅ TOUT EST PRÊT POUR LA BLOCKCHAIN !")
except Exception as e:
    print("💥 Erreur :", e)