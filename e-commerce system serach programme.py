k=int(input('total no. of customers : '))
customer_ids = []
for i in range(k):
    x=int(input('enter the customer ID : '))
    customer_ids.append(x)

target=int(input('Enter the target ID :'))
t=0
for i in range(k):
    if customer_ids[i]==target:
        print('found the ID')
        t=1
        break
if t==0:
    print('did not find it')        