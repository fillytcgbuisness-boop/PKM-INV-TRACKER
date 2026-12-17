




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
