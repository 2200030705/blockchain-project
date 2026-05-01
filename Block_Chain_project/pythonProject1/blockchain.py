import hashlib, json, time
from typing import List

class Transaction:
    def __init__(self, patient_id, patient_name, age, gender, hospital_id, record, doctor, timestamp):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.age = age
        self.gender = gender
        self.hospital_id = hospital_id
        self.record = hashlib.sha256(record.encode()).hexdigest()
        self.doctor = doctor
        self.timestamp = timestamp

    def to_dict(self):
        return self.__dict__

class Block:
    def __init__(self, index, transactions: List[Transaction], timestamp, previous_hash, nonce=0):
        self.index = index
        self.transactions = transactions
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.nonce = nonce
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_data = json.dumps(self.__dict__, default=lambda o: o.to_dict(), sort_keys=True)
        return hashlib.sha256(block_data.encode()).hexdigest()

    def mine_block(self, difficulty):
        prefix = '0' * difficulty
        while not self.hash.startswith(prefix):
            self.nonce += 1
            self.hash = self.compute_hash()

class Blockchain:
    def __init__(self, difficulty=2):
        self.chain = []
        self.unconfirmed_transactions = []
        self.difficulty = difficulty
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis = Block(0, [], time.time(), "0")
        self.chain.append(genesis)

    def add_transaction(self, tx: Transaction):
        self.unconfirmed_transactions.append(tx)

    def mine(self):
        if not self.unconfirmed_transactions:
            return False
        last_block = self.chain[-1]
        block = Block(len(self.chain), self.unconfirmed_transactions, time.time(), last_block.hash)
        block.mine_block(self.difficulty)
        self.chain.append(block)
        self.unconfirmed_transactions = []
        return block.index

    def get_chain(self):
        return [vars(block) for block in self.chain]
