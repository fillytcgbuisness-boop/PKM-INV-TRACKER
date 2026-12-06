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

    #upd hash table name
    def update_name(self, old_name, new_name, product):
        old_index = self.hash_function(old_name)
        bucket = self.buckets[old_index]

        if bucket is None:
            return False

        for entry in bucket:
            if entry[0] == old_name and product in entry[1]:
                entry[1].remove(product)

                if not entry[1]:
                    bucket.remove(entry) #rempoves the name of the card 
                                        #if the card name has no more products
                if not bucket:
                    self.buckets[old_index] = None  #marks bucket empty

                self.insert(new_name, product) #runs insert func with new name
                return True 
                # gpt helped me with this one i had a hard time trying to 
                #figure out how to do this
        return False


    # delete function that deletes items from the hashtable
    #i kinda just reused the code from the update name function
    def delete_product(self, product):
        index = self.hash_function(product.name)
        bucket = self.buckets[index]

        if bucket is None:
            return False

        for entry in bucket:
            if entry[0] == product.name and product in entry[1]:
                entry[1].remove(product)

                if not entry[1]:
                    bucket.remove(entry)

                if not bucket:
                    self.buckets[index] = None

                return True

        return False