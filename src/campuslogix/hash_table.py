from .struktur_data import Node


class HashTable:
    def __init__(self, capacity=16, max_load=0.75):
        self.capacity = capacity
        self.max_load = max_load
        self.size = 0
        self.buckets = [None] * capacity

    def nilai_hash(self, key):
        # Polynomial rolling hash: posisi tiap karakter ikut berpengaruh
        h = 0
        for ch in key:
            h = (h * 131 + ord(ch)) & 0xFFFFFFFF
        # Lipat bit atas ke bit bawah karena kapasitas berupa pangkat 2
        h ^= h >> 16
        return h

    def _hash(self, key):
        return self.nilai_hash(key) % self.capacity

    def search_info(self, key):
        """Kembalikan (value, indeks bucket, jumlah perbandingan)."""
        i = self._hash(key)
        cur, banding = self.buckets[i], 0
        while cur:
            banding += 1
            if cur.key == key:
                return cur.value, i, banding
            cur = cur.next
        return None, i, banding

    def chain(self, indeks):
        """Daftar key pada satu bucket."""
        cur, keys = self.buckets[indeks], []
        while cur:
            keys.append(cur.key)
            cur = cur.next
        return keys

    def load_factor(self):
        return self.size / self.capacity

    def insert(self, key, value):
        i = self._hash(key)
        cur = self.buckets[i]
        while cur:
            if cur.key == key:          # resi sudah ada: perbarui
                cur.value = value
                return
            cur = cur.next
        node = Node(key, value)
        node.next = self.buckets[i]     # sisip di depan chain
        self.buckets[i] = node
        self.size += 1
        if self.load_factor() > self.max_load:
            self._resize(self.capacity * 2)

    def search(self, key):
        cur = self.buckets[self._hash(key)]
        while cur:
            if cur.key == key:
                return cur.value
            cur = cur.next
        return None

    def delete(self, key):
        i = self._hash(key)
        prev, cur = None, self.buckets[i]
        while cur:
            if cur.key == key:
                if prev:
                    prev.next = cur.next
                else:
                    self.buckets[i] = cur.next
                self.size -= 1
                return True
            prev, cur = cur, cur.next
        return False

    def _resize(self, new_capacity):
        old = self.buckets
        self.capacity = new_capacity
        self.buckets = [None] * new_capacity
        for head in old:                # rehashing: indeks dihitung ulang
            while head:
                nxt = head.next
                i = self._hash(head.key)
                head.next = self.buckets[i]
                self.buckets[i] = head
                head = nxt

    def collisions(self):
        terisi = sum(1 for b in self.buckets if b)
        return self.size - terisi

    def longest_chain(self):
        terpanjang = 0
        for cur in self.buckets:
            n = 0
            while cur:
                n, cur = n + 1, cur.next
            terpanjang = max(terpanjang, n)
        return terpanjang
