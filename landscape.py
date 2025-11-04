# class Date:
#     day=''
#     month=''
#     year='' 

#     def setdate(self,day,month,year):
#         self.date=day
#         self.month=month
#         self.year=year
#     def getdate(self):
#         return self.day,self.month,self.year
#     def __str__ (self):
#         print(f'{self.date}-{self.month}-{self.year}')


# d=Date()
# d.setdate("27",'oct','2025')
# d. __str__()
 
# from tkinter import Tk,Label,Entry,Button
# def convertToFah():
#     answer=int(e1.get())*9/5+32
#     l2=Label(root,text='equivalent temperature in fahrenheit is'+str(answer))
#     l2.pack()
# root=Tk()
# root.minsize(300,200)
# root.maxsize(500,400)
# root.title('Temperature Coverter')
# l1=Label(root,text='Enter temperature in celsius:')
# l1.pack()
# e1=Entry(root)
# e1.pack()
# b1=Button(root,text='convert',command=convertToFah)
# b1.pack()
# root.mainloop()


from tkinter import Tk,Label,Entry,Button
root=Tk()
root.minsize(300,200)
root.maxsize(500,400)
# root.geometry('400x300')
e1=Entry(root)
e1.pack()

b1=Button(root,text='convert')
b1.pack()
root.mainloop()


from tkinter import Tk,Label,Entry,Button
class Temperature:
    def __init__ (self):
        super(). __init__ 