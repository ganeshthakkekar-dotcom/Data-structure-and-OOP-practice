lib_members={
    'member1':['a','b','c','d'] ,
    'member4':[] ,
    'member3':['a'],
    'member2':['a','b','c'] }
total_books=0
total_members=0
bookless=0
book_count={}

for i in lib_members:
    books=lib_members[i]

    total_members+=1
    total_books+=len(books)
    if len(books)==0 :
        bookless+=1

    for book in books:
        if book in book_count:
            book_count[book]+=1
        else:
            book_count[book]=1

average=total_books/total_members

highest_book=""
lowest_book=""
highest_count=0
lowest_count=100

for i in book_count:
    count=book_count[i]
    if count > highest_count:
        highest_count=count
        highest_book=i
    if count < lowest_count:
        lowest_count=count
        lowest_book=i

print(f'average: {average}')
print(f'{lowest_book} borrowed only {lowest_count} times')
print(f'{highest_book} borrowed {highest_count} times')
print(f'no. of members who did not borrow any book is {bookless}')

