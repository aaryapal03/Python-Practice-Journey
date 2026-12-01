
#Aarya Pal
#Topic:-ATM Simulation —PIN validation, withdrawal, deposit,and balance inquiry (OOP, exception handling).


from tkinter import *
from tkinter import messagebox

class InvalidPIN(Exception):
    pass

class ATM:
    def __init__(self, root):
        self.root=root
        self.root.title("ATM Simulation")
        self.root.geometry("500x500")
        self.balance=10000
        self.pin="1234"
        self.login_screen()

    def clear(self):
        for w in self.root.winfo_children():
            w.destroy()

    def login_screen(self):
        self.clear()
        Label(self.root,text="ATM Login",font=("Arial",20,"bold")).pack(pady=20)
        Label(self.root,text="Enter PIN").pack()
        self.pin_entry=Entry(self.root,show="*")
        self.pin_entry.pack(pady=5)
        Button(self.root,text="Login",command=self.login,width=20).pack(pady=20)

    def login(self):
        try:
            p=self.pin_entry.get()
            if p!=self.pin:
                raise InvalidPIN("Invalid PIN")
        except InvalidPIN as e:
            messagebox.showerror("Error",str(e))
        else:
            self.home()
          finally:
            pass

    def home(self):
        self.clear()
        Label(self.root,text="ATM Dashboard",font=("Arial",18,"bold")).pack(pady=20)
        Button(self.root,text="Deposit",width=20,command=self.deposit_screen).pack(pady=5)
        Button(self.root,text="Withdraw",width=20,command=self.withdraw_screen).pack(pady=5)
        Button(self.root,text="Balance Inquiry",width=20,command=self.show_balance).pack(pady=5)
        Button(self.root,text="Logout",width=20,command=self.login_screen).pack(pady=5)

    def deposit_screen(self):
        self.amount_screen("Deposit",self.deposit)

    def withdraw_screen(self):
        self.amount_screen("Withdraw",self.withdraw)

    def amount_screen(self,title,func):
        self.clear()
        Label(self.root,text=title,font=("Arial",18,"bold")).pack(pady=20)
        Label(self.root,text="Enter Amount").pack()
        self.amount=Entry(self.root)
        self.amount.pack()
        Button(self.root,text=title,command=func,width=20).pack(pady=10)
        Button(self.root,text="Back",command=self.home,width=20).pack()
   
    def deposit(self):
        try:
            amt=float(self.amount.get())
            if amt<=0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error","Enter valid amount.")
        else:
            self.balance+=amt
            messagebox.showinfo("Success",f"Deposited ₹{amt}")
            self.home()
        finally:
            pass

    def withdraw(self):
        try:
            amt=float(self.amount.get())
            if amt<=0:
                raise ValueError
            if amt>self.balance:
                raise Exception("Insufficient Balance")
        except ValueError:
            messagebox.showerror("Error","Enter valid amount.")
        except Exception as e:
            messagebox.showerror("Error",str(e))
        else:
            self.balance-=amt
            messagebox.showinfo("Success",f"Withdrawn ₹{amt}")
            self.home()
        finally:
            pass

    def show_balance(self):
        messagebox.showinfo("Balance",f"Current Balance: ₹{self.balance}")

root=Tk()
ATM(root)
root.mainloop()     
