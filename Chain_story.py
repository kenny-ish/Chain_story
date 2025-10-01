from web3 import Web3,HTTPProvider
import time
from eth_account import Account
import random
import concurrent.futures
url = 'https://odyssey.storyrpc.io'
web3 = Web3(HTTPProvider(url))
chainId = web3.eth.chain_id

def send(key):

    my_account = Account.from_key(key).address
    target= web3.to_checksum_address('')
    ether = 9.6
    gas = 1000
    # gas_priority = round(random.uniform(0.02, 0.04),6)
    gas_priority= 100
    gaslimit = 500000
    
    data = f''
        
    nonce = web3.eth.get_transaction_count(my_account)
    
    tx = {
        'from': my_account,
        'chainId': chainId,
        'nonce': nonce,
        'to': target,
        'value': web3.to_wei(ether, 'ether'),
        'gas': gaslimit,
        'maxFeePerGas': web3.to_wei(gas, 'gwei'),
        'maxPriorityFeePerGas': web3.to_wei(gas_priority, 'gwei'),
        'data': data
    }
    
    signed_tx = web3.eth.account.sign_transaction(tx, key)
    tx_hash = web3.eth.send_raw_transaction(signed_tx.rawTransaction)
    print(web3.to_hex(tx_hash))
    print('Your tx was sent')

    
if __name__ == '__main__':
    keys = [    
            ''
    ]
    gasWant = 500
    
                
    send(keys[0])
        
        