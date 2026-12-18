def count_pass_fail(marks):
   if not  marks:
      print("noo marks  availiable")
      return
   pass_count=0
   fail_count=0
   for i in marks:
              if i>=50:
                  pass_count+=1
              else:
                  fail_count+=1
   print("total pass:-",pass_count)               
   print("total fail:-",fail_count)
  
count_pass_fail([67,45,23])  
count_pass_fail([])  
count_pass_fail([67,89,34])  
