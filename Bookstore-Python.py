import mysql.connector as my
def AddBook():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     n=int(input("Enter no. of books to add: "))
     for i in range(n):
          s=input("Is the book part of a series? (y/n): ")
          if s=='y' or s=='Y':
               title=input("Enter book title: ")
               author=input("Enter author: ")
               genre=input("Enter genre: ")
               copies=int(input("Enter no. of copies: "))
               price=float(input("Enter price: "))
               series=input("Enter series: ")
               sno=int(input("Enter no. in series: "))
               query="insert into bookstore values('{}','{}','{}',{},'{}',{},{})"
               query=query.format(title,author,series,sno,genre,copies,price)
               cursor.execute(query)
               db.commit()
          else:
               title=input("Enter book title: ")
               author=input("Enter author: ")
               genre=input("Enter genre: ")
               copies=int(input("Enter no. of copies: "))
               price=float(input("Enter price: "))
               query="insert into bookstore(Book_Title,Author,Genre,Copies,Price) values('{}','{}','{}',{},{})"
               query=query.format(title,author,genre,copies,price)
               cursor.execute(query)
               db.commit()
          if cursor.rowcount != 0:
               print("New records updated successfully!")
def AddCustomer():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     n=int(input("Enter no. of customer records to add: "))
     for i in range(n):
          s=input("Is the customer a member? (y/n): ")
          if s=='y' or s=='Y':
               member = "Yes"
               cid =int(input("Enter customer ID: "))
               cname=input("Enter customer Name: ")
               phone=input("Enter phone number: ")
               title=input("Enter book title: ")
               copies = int(input("Enter no. of copies purchased: "))
               query="insert into customer values({},'{}','{}','{}','{}',{})"
               query=query.format(cid,cname,member,phone,title,copies)
               cursor.execute(query)
               db.commit()
          else:
               member = "No"
               cid =int(input("Enter customer ID: "))
               cname=input("Enter customer Name: ")
               title=input("Enter book title: ")
               copies = int(input("Enter no. of copies purchased: "))
               query="insert into Customer(CID,CName,Member,Book_Title,No_Copies) values({},'{}','{}','{}',{})"
               query=query.format(cid,cname,member,title,copies)
               cursor.execute(query)
               db.commit()
          if cursor.rowcount != 0:
               print("New records updated successfully!")

def Add():
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Add Book Record")
          print("2. Add Customer Record")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               AddBook()
          elif ch=='2':
               AddCustomer()
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")
     
def UpdateBook():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Update Book Title")
          print("2. Update Author ")
          print("3. Update Series ")
          print("4. Update Series Number ")
          print("5. Update Genre ")
          print("6. Update Copies ")
          print("7. Update Price ")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               title=input("Enter Book Title to update: ")
               new=input("Enter new book title: ")
               query="update bookstore set Book_Title = '"+str(new)+"' where Book_Title = '"+str(title)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='2':
               author=input("Enter Author to update: ")
               new=input("Enter new author: ")
               query="update bookstore set Author = '"+str(new)+"' where Author = '"+str(author)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='3':
               series=input("Enter Series to update: ")
               new=input("Enter new series: ")
               query="update bookstore set Series = '"+str(new)+"' where Series = '"+str(series)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='4':
               title=input("Enter Book Title to update series number: ")
               new=int(input("Enter new series number: "))
               query="update bookstore set No_In_Series = '"+str(new)+"' where Book_Title='"+str(title)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='5':
               title=input("Enter Book Title to update genre: ")
               new=input("Enter new genre: ")
               query="update bookstore set Genre= '"+str(new)+"' where Book_Title= '"+str(title)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='6':
               title=input("Enter Book Title to update copies: ")
               new=int(input("Enter new no. of copies: "))
               query="update bookstore set Copies= '"+str(new)+"' where Book_Title = '"+str(title)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          elif ch=='7':
               title=input("Enter Book Title to update price: ")
               new=float(input("Enter new price: "))
               query="update bookstore set Price= '"+str(new)+"' where Book_Title = '"+str(title)+"'"
               cursor.execute(query)
               db.commit()
               if cursor.rowcount != 0:
                    print("New records updated successfully!")
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")
def UpdateCustomer():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     name=input("Enter Customer Name to make a member: ")
     phone=input("Enter phone number: ")
     query1="update customer set Member= 'Yes' where cname = '"+str(name)+"'"
     query2="update customer set Phone= '"+str(phone)+"' where cname = '"+str(name)+"'"
     cursor.execute(query1)
     cursor.execute(query2)
     db.commit()
     if cursor.rowcount != 0:
          print("New records updated successfully!")
def Update():
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Update Book Record")
          print("2. Update Membership Status of Customer")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               UpdateBook()
          elif ch=='2':
               UpdateCustomer()
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")
def Delete():
     db=my.connect(host="localhost",user="root",password="sql123",database="sudeshnadb")
     cursor=db.cursor()
     title=str(input("Enter Book Title to delete records: "))
     cursor.execute("Delete from bookstore where Book_Title = '"+str(title)+"'")
     db.commit()
     c=cursor.rowcount
     if(c==0):
          print("Delete Error! Record does not exist...")
     else:
          print("Record deleted successfully!")
     cursor.close()
def Disp():
     db=my.connect(host="localhost",user="root",password="sql123",database="sudeshnadb")
     cursor=db.cursor()
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Display Book Details ")
          print("2. Display by Author ")
          print("3. Display by Series ")
          print("4. Display by Copies")
          print("5. Display by Price")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               title=input("Enter book title to display details: ")
               cursor.execute("select * from bookstore where Book_Title = '"+str(title)+"'")
               results = cursor.fetchone()
               for row in results:
                    print(row)
          elif ch=='2':
               author=input("Enter author to display details: ")
               print("Books by Author ", author,": ")
               cursor.execute("select * from bookstore where Author = '"+str(author)+"'")
               results = cursor.fetchall()
               for row in results:
                    print("Book Title = ", row[0] )
                    print("Author = ", row[1])
                    print("Series = ", row[2])
                    print("No. in Series = ", row[3])
                    print("Genre = ", row[4])
                    print("Copies = ", row[5])
                    print("Price = ", row[6], "\n")
          elif ch=='3':
               series=input("Enter series to display details: ")
               print("Books in Series ", series,": ")
               cursor.execute("select * from bookstore where Series = '"+str(series)+"' order by No_In_Series")
               results = cursor.fetchall()
               for row in results:
                    print("Book Title = ", row[0] )
                    print("Author = ", row[1])
                    print("Series = ", row[2])
                    print("No. in Series = ", row[3])
                    print("Genre = ", row[4])
                    print("Copies = ", row[5])
                    print("Price = ", row[6], "\n")
          elif ch=='4':
               copies=int(input("Enter no. of copies to display details: "))
               print("Books with no. of copies ", copies,": ")
               cursor.execute("select * from bookstore where Copies = '"+str(copies)+"'")
               results = cursor.fetchall()
               for row in results:
                    print("Book Title = ", row[0] )
                    print("Author = ", row[1])
                    print("Series = ", row[2])
                    print("No. in Series = ", row[3])
                    print("Genre = ", row[4])
                    print("Copies = ", row[5])
                    print("Price = ", row[6], "\n")
               if cursor.rowcount == 0:
                    print("No books with ", copies," copies!")
          elif ch=='5':
               c='y'
               while(c=='y' or c=='Y'):
                    print("Price in range:")
                    print("1. 0-499")
                    print("2. 500-999 ")
                    print("3. 1000-1499")
                    print("4. 1500-2000")
                    print("*. Quit ")
                    ch = input("Please Select your choice: ")
                    if ch=='1':
                         print("Books with price in range 0-499: ")
                         cursor.execute("select * from bookstore where Price between 0 and 499")
                         results = cursor.fetchall()
                         for row in results:
                              print("Book Title = ", row[0] )
                              print("Author = ", row[1])
                              print("Series = ", row[2])
                              print("No. in Series = ", row[3])
                              print("Genre = ", row[4])
                              print("Copies = ", row[5])
                              print("Price = ", row[6], "\n")
                         if cursor.rowcount == 0:
                              print("No books with price in range 0-499!")
                    elif ch=='2':
                         print("Books with price in range 500-999: ")
                         cursor.execute("select * from bookstore where Price between 500 and 999")
                         results = cursor.fetchall()
                         for row in results:
                              print("Book Title = ", row[0] )
                              print("Author = ", row[1])
                              print("Series = ", row[2])
                              print("No. in Series = ", row[3])
                              print("Genre = ", row[4])
                              print("Copies = ", row[5])
                              print("Price = ", row[6], "\n")
                         if cursor.rowcount == 0:
                              print("No books with price in range 500-999!")
                    elif ch=='3':
                         print("Books with price in range 1000-1499: ")
                         cursor.execute("select * from bookstore where Price between 1000 and 1499")
                         results = cursor.fetchall()
                         for row in results:
                              print("Book Title = ", row[0] )
                              print("Author = ", row[1])
                              print("Series = ", row[2])
                              print("No. in Series = ", row[3])
                              print("Genre = ", row[4])
                              print("Copies = ", row[5])
                              print("Price = ", row[6], "\n")
                         if cursor.rowcount == 0:
                              print("No books with price in range 1000-1499!")
                    elif ch=='4':
                         print("Books with price in range 1500-2000: ")
                         cursor.execute("select * from bookstore where Price between 1500 and 2000")
                         results = cursor.fetchall()
                         for row in results:
                              print("Book Title = ", row[0] )
                              print("Author = ", row[1])
                              print("Series = ", row[2])
                              print("No. in Series = ", row[3])
                              print("Genre = ", row[4])
                              print("Copies = ", row[5])
                              print("Price = ", row[6], "\n")
                         if cursor.rowcount == 0:
                              print("No books with price in range 1500-2000!")
                    else:
                         print("Exit")
                         break
               else:
                    print("You have entered an Invalid option!")
               c=input("Do u want to continue (Y. Yes / N. No)? ")
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")

def Dispall():
     try:
          db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
          cursor=db.cursor()
          cursor.execute("select * from bookstore")
          results = cursor.fetchall()
          print("Total No. of books in Bookstore = ",cursor.rowcount)
          for row in results:
               print("Book Title = ", row[0] )
               print("Author = ", row[1])
               print("Series = ", row[2])
               print("No. in Series = ", row[3])
               print("Genre = ", row[4])
               print("Copies = ", row[5])
               print("Price = ", row[6], "\n")
     except:
          print("Error! unable to fetch data")
def DispAllCust():
     try:
          db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
          cursor=db.cursor()
          cursor.execute("select distinct cname from customer")
          results = cursor.fetchall()
          print("Total No. of customers = ",cursor.rowcount)
          print(results)
     except:
          print("Error! unable to fetch data")
def DispCust():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     name=input("Enter customer to display details: ")
     cursor.execute("select * from customer where cname = '"+str(name)+"'")
     results = cursor.fetchall()
     for row in results:
          print("Customer ID = ", row[0] )
          print("Customer Name = ", row[1])
          print("Is the Customer a Member? ", row[2])
          print("Phone Number = ", row[3])
          print("Book Title = ", row[4])
          print("Copies Purchased = ", row[5], "\n")
def DispCustomer():
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Display Records of a Customer")
          print("2. Display All Customers")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               DispCust()
          elif ch=='2':
               DispAllCust()
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")
def Price():
     db=my.connect(host="localhost",user="root",password="sql123",database= "sudeshnadb")
     cursor=db.cursor()
     name=input("Enter customer name to display price: ")
     q1="select * from customer where cname= '"+str(name)+"' and no_copies>5"
     cursor.execute(q1)
     values1 = cursor.fetchall()
     if values1 == []:
          q2="select * from customer where cname= '"+str(name)+"' and phone is null"
          cursor.execute(q2)
          values2 = cursor.fetchall()
          if values2 == []:
               query="select Cname,Member,No_Copies,Customer.Book_Title,Price,Price*0.12 as GST,(price*0.10)\
as Membership_Discount, ((Price*No_Copies)+(price*0.12))-(price*0.10) as Total_Price from Bookstore, Customer \
where Customer.Book_Title=Bookstore.Book_Title and Cname = '"+str(name)+"'"
               cursor.execute(query)
               result=cursor.fetchall()
               for row in result:
                    print("Customer Name = ", row[0] )
                    print("Is the Customer a Member? ", row[1])
                    print("Copies Purchased ", row[2])
                    print("Book Title = ", row[3])
                    print("Price = ", row[4])
                    print("GST = ", row[5])
                    print("Membership Discount = ", row[6])
                    print("Total Price = ", row[7], "\n") 
          else:
               query="select Cname,Member,No_Copies,Customer.Book_Title,Price,Price*0.12 as GST,\
((Price*No_Copies)+(price*0.12))as Total_Price from Bookstore, Customer where \
Customer.Book_Title=Bookstore.Book_Title and Cname = '"+str(name)+"'"
               cursor.execute(query)
               result=cursor.fetchall()
               for row in result:
                    print("Customer Name = ", row[0] )
                    print("Is the Customer a Member? ", row[1])
                    print("Copies Purchased ", row[2])
                    print("Book Title = ", row[3])
                    print("Price = ", row[4])
                    print("GST = ", row[5])
                    print("Total Price = ", row[6], "\n")
     else:
          q2="select * from customer where cname= '"+str(name)+"' and phone is null"
          cursor.execute(q2)
          values2 = cursor.fetchall()
          if values2 == []:
               query="select Cname,Member,No_Copies,Customer.Book_Title,Price,Price*0.12 as GST,(price*0.10)\
as Membership_Discount, (price*0.05) as Copies_Discount, \
((Price*No_Copies)+(price*0.12))-((price*0.05)+(price*0.10)) as Total_Price from Bookstore, Customer \
where Customer.Book_Title=Bookstore.Book_Title and Cname = '"+str(name)+"'"
               cursor.execute(query)
               result=cursor.fetchall()
               for row in result:
                    print("Customer Name = ", row[0] )
                    print("Is the Customer a Member? ", row[1])
                    print("Copies Purchased ", row[2])
                    print("Book Title = ", row[3])
                    print("Price = ", row[4])
                    print("GST = ", row[5])
                    print("Membership Discount = ", row[6])
                    print("Copies Discount = ", row[7])
                    print("Total Price = ", row[8], "\n") 
          else:
               query="select Cname,Member,No_Copies,Customer.Book_Title,Price,Price*0.12 as GST,\
price*0.05 as Copies_Discount,((Price*No_Copies)+(price*0.12))as Total_Price from Bookstore, Customer \
where Customer.Book_Title=Bookstore.Book_Title and Cname = '"+str(name)+"'"
               cursor.execute(query)
               result=cursor.fetchall()
               for row in result:
                    print("Customer Name = ", row[0] )
                    print("Is the Customer a Member? ", row[1])
                    print("Copies Purchased ", row[2])
                    print("Book Title = ", row[3])
                    print("Price = ", row[4])
                    print("GST = ", row[5])
                    print("Copies Discount = ", row[6])
                    print("Total Price = ", row[7], "\n")
def Menu():
     c='y'
     while(c=='y' or c=='Y'):
          print("1. Add Book/Customer Record")
          print("2. Update Book Record/Make a Customer a Member")
          print("3. Delete Book Record")
          print("4. Display Book Records ")
          print("5. Display all Book Records ")
          print("6. Display Customer Records ")
          print("7. Display Total Price for a Customer ")
          print("*. Quit ")
          ch = input("Please Select your choice: ")
          if ch=='1':
               Add()
          elif ch=='2':
               Update()
          elif ch=='3':
               Delete()
          elif ch=='4':
               Disp()
          elif ch=='5':
               Dispall()
          elif ch=='6':
               DispCustomer()
          elif ch=='7':
               Price()
          else:
               print("Exit")
               break
     else:
          print("You have entered an Invalid option!")
     c=input("Do u want to continue (Y. Yes / N. No)? ")
Menu()
