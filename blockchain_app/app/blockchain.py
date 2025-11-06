import time, hashlib, json
from typing import List

class Block:
    def __init__(self, index, timestamp, data, prev_hash, nonce=0):
        self.index=index
        self.timestamp=timestamp
        self.data=data
        self.prev_hash=prev_hash
        self.nonce=nonce
        self.hash=self.compute_hash()
    def compute_hash(self):
        blk=json.dumps(self.__dict__, sort_keys=True)
        return hashlib.sha256(blk.encode()).hexdigest()
class Blockchain:
    difficulty=3
    def __init__(self):
        self.chain=[]
        self.create_genesis()
    def create_genesis(self):
        g=Block(0,time.time(),"genesis","0")
        self.chain.append(g)
    def add_block(self, data):
        prev=self.chain[-1]
        new=Block(prev.index+1,time.time(),data,prev.hash)
        while not new.hash.startswith("0"*self.difficulty):
            new.nonce+=1
            new.hash=new.compute_hash()
        self.chain.append(new)
        return new
