print("ATM Cash Dispenser")

notes=[100,50,20,10,5,1]
total={n:0 for n in notes}
customers=dispensed=0

while True:

    name = input("Enter customer name: ")

    amount = int(input(f"Hello {name}! Enter withdrawal amount: "))

    if amount<=0:
      print("Invalid amount,\n")
      continue

    print(f"\nDispensing {amount} units for {name}" )
    remaining=amount

    for note in notes:
       count=remaining//note
       if count:
          print(f"{count}x {note}- unit note(s)- {count*note}")
       
          total [note]+=count
          remaining%=note

customers+=1
disepnsed+=amount

if input("\nNext customer? (yes/no): ").lower() != "yes":

  breaks



print("\nDaily Denomination Report")
for note in notes:
   if total[note]:
    print(f"{note}- unit notes dispensed: {total[note]}{'='* total[note]}")

print(f"Custo")


       