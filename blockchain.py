import hashlib
import json
from time import time


class Block:

    def __init__(self, index, transactions, timestamp, previous_hash):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.calculate_hash()

    def calculate_hash(self):

        block_string = json.dumps({
            "index": self.index,
            "transactions": self.transactions,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "nonce": self.nonce
        }, sort_keys=True).encode()

        return hashlib.sha256(block_string).hexdigest()

    def mine_block(self, difficulty):

        target = "0" * difficulty

        while self.hash[:difficulty] != target:
            self.nonce += 1
            self.hash = self.calculate_hash()

        print(f"Block mined: {self.hash}")


class Blockchain:

    def __init__(self):
        self.chain = [self.create_genesis_block()]
        self.difficulty = 4

    def create_genesis_block(self):
        return Block(0, "Genesis Block", time(), "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_block):
        new_block.previous_hash = self.get_latest_block().hash
        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)

    def is_chain_valid(self):

        for i in range(1, len(self.chain)):

            current_block = self.chain[i]
            previous_block = self.chain[i - 1]

            if current_block.hash != current_block.calculate_hash():
                return False

            if current_block.previous_hash != previous_block.hash:
                return False

        return True


# ---------------- RUN CODE ---------------- #

my_blockchain = Blockchain()

print("Mining Block 1...")
my_blockchain.add_block(Block(1, {"from": "Alice", "to": "Bob", "amount": 5}, time(), ""))

print("Mining Block 2...")
my_blockchain.add_block(Block(2, ["Bob pays Charlie 2 BTC"], time(), ""))

print("\nBlockchain Valid:", my_blockchain.is_chain_valid())

for block in my_blockchain.chain:
    print("\n----------------")
    print("Index:", block.index)
    print("Transactions:", block.transactions)
    print("Timestamp:", block.timestamp)
    print("Previous Hash:", block.previous_hash)
    print("Hash:", block.hash)