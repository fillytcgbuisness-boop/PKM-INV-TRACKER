class HashTable:

    def __init__(self):
        self.size = 10
        self.buckets = [None] * self.size


    def hash_function(self, card_name):
        total = 0

        for letter in card_name: #goes thru each letter and turns it to a number
            total += ord(letter)#ord function converts letters to unicode

        return total % self.size #ensures result is between 0-9 can b more
                                 #if u make self.size bigger


 #insert function
    def insert(self, card_name, product):
        index = self.hash_function(card_name) #finds index by running hash function

        #check if bucket is empty, if it contains same card
        if self.buckets[index] is None:
            self.buckets[index] = (card_name, [product])

        elif self.buckets[index][0] == card_name:
            self.buckets[index][1].append(product) #add another product to existing list

        else:
            self.buckets[index] = (card_name, [product])

    #search function
    def search(self, card_name):
        index = self.hash_function(card_name)

        bucket = self.buckets[index]

        #checks if bucket is empty then checks if bucket contains the 
        #cardname being searched for then it returns bucket if found
        if bucket is not None and bucket[0] == card_name:
            return bucket[1]

        else:
            return [] #else returns empty list


table = HashTable()

print(table.hash_function("CAT"))
print(table.hash_function("PIKACHU"))