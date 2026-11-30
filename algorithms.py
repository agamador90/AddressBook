# Write your CUSTOM search algorithm (a function) and an sorting algorithm (a function) AS DESCRIBED IN THE ASSIGNMENT INSTRUCTIONS here
# You MAY NOT USE any pre-built python functions

def merge_sort(list):#we need to call this method from the main.py to start the sorting process
    
    merge_recurse(list,0,len(list)-1) #calling the recurse function
    
def merge_recurse(list,left,right):
    
    if left >= right:
        return
    
    middle = (left + right) // 2    
    
    merge_recurse(list,left,middle)
    merge_recurse(list,middle + 1,right)
    merge(list,left,middle,right) #calling the merge fuction
    
def merge(list,left,middle,right):
    
    storage = []
    i = left
    j = middle + 1
    
    while i<= middle and j <= right:
        #comparing contacts first_names first then adding the lower elements to the temporal list          
        if list[i].first_name.lower() <= list[j].first_name.lower(): #we have to use lower() to make sure the comparisson be accurate  
            storage.append(list[i])   
            i += 1
        else:
            storage.append(list[j])
            j += 1  
    #now we need to add the remaining portions of the list to the storage    
    #We can also use the method extend() in python for both steps but I will use while loops                      
    while i <= middle: 
        storage.append(list[i])
        i += 1
        
    while j <= right:
        storage.append(list[j])
        j += 1
        
    #finally we return sorted values to the original list. The Textbook use a while loop for this step but I'm gonna use slicing.   
    list[left:right+1] = storage #when we do slicing we need to include the last element because is not inclusive
    
def binary_search(list,first_name,last_name):
    
    low = 0
    high = len(list)-1
        
    while low <= high:
        
        middle = (low + high) // 2
        if list[middle].first_name.lower() == first_name.lower() and list[middle].last_name.lower() == last_name.lower(): #always check if the middle is the same value
            return list[middle]
        elif list[middle].first_name.lower() < first_name.lower(): #if the middle is lower then we search the after values
            low = middle + 1
        else: #if the middle is greater, then we search the precedent values.
            high = middle - 1
    return None             
    
        