Development Log / Development Issues

4/12/2026 AM - Development has just begun; the programme has the product and inventory classes, and my tests have shown me that the products can be made, stored and displayed properly. Python couldn't import the Product class; I fixed it by saving the files and running them again. Sometimes stuff doesn't update properly until you save in VSCode on Mac. Python also couldn't locate the project file when I pressed Run, so I had to use commands in the terminal; this seems to have fixed itself. This is written 15min later, and the issue is back; not sure what's going on, but I will stick to using the terminal to execute stuff. I have added a menu today to interact with the script to make testing easier as well. The menu lets us use the app, and so far it has two features: add item and show inventory. I just realised we also have no input validation, so I'm going to need to add that before I can work on anything else before I can forget. It cannot be possible for users to enter stuff like -5 for quantity, and it is a silly oversight.

Creating this, I have realised a crucial flaw in my idea. A hash table that finds items by SKU might be most effective, but it is not the most convenient or realistic for the user as they would have to memorise every record's SKU, which is unrealistic. Instead, I will change the Hash tables to use the card names as the key. The core ideas stay the same, separate chaining will still be used to handle collisions, which occur when different card names are mapped to the same bucket index. This design should be much easier for the user to use.

04/12/2026 PM - I started to add hash tables. I am making another class for the hashtable and im going to use a simple hash that converts my letters to Unicode one by one using a loop and then uses % (modulo) operator to turn them into a number that fits in the bucket (0-9). Created an insert function that adds items to the tables. I then went to my main.py to use the hashtable in my main code. I then created search function to search the hash tables and I'm going to add that as a feature in the main GUI. Had to change the exit function to work on menu number 4 rather than 3.
05/12/2026 AM - Added some more search functionality, i.e search by set and search by category. Quite easy to do as I just used the same search as search by name but changed the name to the respective variable being searched for. I updated the search algorithm to include the new search options. The search options work well, and I added them to the main menu easily. Now that I have done Test 6, I realised that my hash tables won't work in their current state. I went to do some research on how I can fix this and talked about it in my essay because I didn't know about this issue when I first created it. I will need to implement parallel chaining in the hash table. After implementing the change by changing how the insert function works in my hashtable class, I tested it, which can be seen in test 7. During Test 8, I looked at how changing the hash table structure affected the other methods that use it. I realised that my original search method was designed for buckets containing a single entry, whereas separate chaining allows multiple entries in each bucket. I updated the search method to loop through every entry in the selected bucket, check the card name and return the associated products.

05/12/2026 PM - With hash tables now being finished and working, I'm going to move on to the development of the next major feature, updating items. I added the update function using both the main.py script and the inventory.py class to help dev it and make the architecture look better. Next I'm going to be testing it in test log 10. I had to add update method to my hashtable class. I had to get AI to help me a bit for the update function because i didnt really understand how the commands around a hashtable work.

"

            if not entry[1]:
                bucket.remove(entry) #if the bucket empty now removes
                                    #empty charizard entry

            if not bucket:
                self.buckets[old_index] = None  #emptys bucket if its empty
                                                #empty bucket marked by none
"

This is what AI helped me with. After testing this feature and making sure everything is working smoothly and none of the methods are messing with each other I realised i need to make a delete function to delete records so I started to do that by creating it in inventory function and calling it in main and making a new main menu option.

06/12/2026 - Started working on the hash table deletion method too, as if I remove from my py list, I also need to remove from the hashtable. By working on it, I mean pretty much recreating the deletion part of the update method and then naming the method delete_product. The delete function is done, and now I need to start working on the merge sort class so I can do something like sort by price. The merge function was basically just splitting a list in half and then sorting it and one by one adding the items back to the original list (not the inventory but the original list created locally in the "class") based on which was larger. I will now test it to make sure it works properly.

During testing i realised i forgot to put sort_by variable in part of the sort algorithm. When trying to use sort algorithm, even though i added 4 items into the inventory i only managed to get 1 out of the sort. After a while of thinking and a depressing coding session i realised that its because we are not adding the remaining products from the two halves of the sort only one side.

" # Add any remaining products from the left half while left < len(left_half): sorted_list.append(left_half[left]) left += 1

# Add any remaining products from the right half
while right < len(right_half):
    sorted_list.append(right_half[right])
    right += 1

return sorted_list
"

This is the code I added to solve this problem.

With this, the app is done; all that's left to do now is testing, which will be in the test log



Test Log

Test 1 - 4/12/2026 AM - Tested the basic function of product and inventory classes by adding a product and printing it.

Test: Passed

Test 2 - 4/12/2026 AM - Tested the new menu system which worked well. Menu now lets us add items and see our inventory and quit the app.

Test : Passed

Test 3 - 4/12/2026 AM - Testing the input validation function

Test: Passed, although initially not working due to not saving the file after adding the method.

Test 4 - 4/12/2026 PM - Testing the basic hash tables

Test: Passed

Test 5 - 05/12/2026 - Tested the new search options ( search by name, category, set name and partial name.

Test: Passed

Test 6 - 05/12/2026 - Testing if two things with the same index can coexist in the hash tables otherwise, we can only have one item per bucket

Test: Failed - After doing some more research, I now realise that I need to use something called "parallel chaining"; this allows buckets to hold more than one entry, which we will definitely need. Wrote more about this issue in devlog

Test 7 - 05/12/2026 - Testing to see if updates hash table insert method lets me insert multiple items per bucket.

Test : Passed

Test 8 - 05/12/2026 - Testing capabilities of the new hash tables

Test : failed; the search method needs to be updated to search through every entry in the bucket rather than just the first one.

Test 9 - 05/12/2026 - New search algorithm made that goes through every entry in the bucket.

Test : passed

Test 10 - 05/12/2026 - Tested the new hash tables search method through main menu

test : passed

Test 11 - 05/12/2026 - Checking update function works

Test : Failed : during the test, the update worked, and when I used display inventory it showed the correct inventory; even the linear search (partial name search) provided the correct results; however, the hash tables didn't. This is because they are a separate list that isn't updated automatically, unlike the products value. To fix this, I need to have the hash tables also updated inside the update function/method not sure which to put it in yet.

Test 12 - 05/12/2026 - Testing if the fixed version works

Test : Everything now works well with the update function

Test 13 - 06/12/2026 - testing new sort function

Test : Failed - The sort only returned one item. explained in devlog page 3

Test 14 - 06/12/2026 - sort function take 2

test : passed

APP DESIGN FINISHED - EVERYTHING AFTER TEST 14 IS FINAL FUNCTIONALITY TESTING

Test 15 - Large dataset testing

Generated 1,000 products and tested Merge Sort and hash table lookups.

Result: Passed - Sorting and lookups worked correctly.

Test 16 - Functional testing

Tested adding, updating, deleting, searching, sorting and empty inventory behaviour.

Result: Passed - All functions worked as expected.

Test 17 - Edge-case testing

Tested duplicate names, CAT/ACT hash collisions, zero values, invalid inputs and hash table synchronisation.

Result: Passed - All edge cases were handled correctly.
