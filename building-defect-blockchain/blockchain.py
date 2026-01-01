from web3 import Web3

GANACHE_URL = "http://127.0.0.1:7545"
SENDER_ADDRESS = "0x2f2e435c945Ce37Fd3D3264630C9455B5A08BcC9"
PRIVATE_KEY = "0xb6157da0ed3fb0170ca72fef4931556b4190cb11cce7a9fa2c37e72518a2bf84"
CONTRACT_ADDRESS = "0x1aEac4D1428F4DA6d684E4eE64c1b5B847A74C7E"

ABI = [{
    "inputs": [
        {"name": "_reportHash", "type": "string"},
        {"name": "_location", "type": "string"},
        {"name": "_status", "type": "string"}
    ],
    "name": "addRecord",
    "outputs": [],
    "stateMutability": "nonpayable",
    "type": "function"
}]

def save_to_blockchain(report_hash, location, status):
    w3 = Web3(Web3.HTTPProvider(GANACHE_URL))
    assert w3.is_connected(), "❌ Ganache non connecté"

    contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=ABI)
    txn = contract.functions.addRecord(report_hash, location, status).build_transaction({
        'from': SENDER_ADDRESS,
        'nonce': w3.eth.get_transaction_count(SENDER_ADDRESS),
        'gas': 300000,
        'gasPrice': w3.to_wei(2, 'gwei')
    })

    signed = w3.eth.account.sign_transaction(txn, PRIVATE_KEY)
    tx_hash = w3.eth.send_raw_transaction(signed.raw_transaction)
    w3.eth.wait_for_transaction_receipt(tx_hash)
    return w3.to_hex(tx_hash)