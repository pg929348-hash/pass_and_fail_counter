def count_pass_fail(marks):
   if not  marks:
      print("noo marks  availiable")
      return
   highest_marks=marks[0]
   lowest_marks=marks[0]
   pass_count=0
   fail_count=0
   total_students=0
   total=0
   for i in marks:
           if highest_marks<i:
               highest_marks=i
               lowest_marks=lowest_marks
           elif lowest_marks>i:
               lowest_marks=i
               highest_marks= highest_marks
   for i in marks:
              total+=i
              total_students+=1
              if i>=50:
                  pass_count+=1
              else:
                  fail_count+=1
   print("total pass:-",pass_count)               
   print("total fail:-",fail_count)
   print("total:-",total)
   average=total/total_students
   pass_percentage=pass_count/total_students*100
   print("pass percentage:-",round(pass_percentage,2),"%")
   print("total average:-",(round(average,2)))
   if average >=85:
       print("A grade")
   elif average >=50:
       print("B grade")
   else:
       print("C grade")
   print("highest mark:-",highest_marks)
   print("lowest mark:-",lowest_marks)        
  
count_pass_fail([67,45,23])  
count_pass_fail([])  
count_pass_fail([67,89,34])  
count_pass_fail([67,89,12,50]) 
count_pass_fail([50,50,50]) 
