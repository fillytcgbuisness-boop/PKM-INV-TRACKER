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


 #insert function adjusted for paralel chaining
    def insert(self, card_name, product):
        index = self.hash_function(card_name)
        bucket = self.buckets[index]

        if bucket is None:
            self.buckets[index] = [(card_name, [product])] #if bucket empty simply add card

        else:
            for entry in bucket: #for every entry in the bucket check if the 0 index is the 
                if entry[0] == card_name:
                    entry[1].append(product) #adds card to quanitity
                    return
            #if the loop returns this line wont play whereas if the loop wont return
            #add new item to bucket
            bucket.append((card_name, [product]))



    #search function
    def search(self, card_name):
        index = self.hash_function(card_name)
        bucket = self.buckets[index]

        #checks if bucket is empty then checks if bucket contains the 
        #cardname being searched for then it returns bucket if found
        if bucket is None:
            return []
        for entry in bucket:
            if entry[0] == card_name:
                return entry[1]
        return

    #genuinely i feel so smart after making this because i lowkey understand
    #how it works 10x better now im a very visual learner and i can now
    #visualise the hash tables alot easier.
