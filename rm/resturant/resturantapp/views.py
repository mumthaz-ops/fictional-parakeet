from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
import random
from django.core.mail import send_mail
import mysql.connector
import json

db = mysql.connector.connect(host="localhost",user="root",password="",database="restaurant")
c = db.cursor()
# Create your views here.
def index(request):
    return render(request,"index.html")


def login(request):
    msg = " "
    if request.method == "POST":  # Ensure the request method is POST
        print("Debug: Received POST data:", request.POST)  # Debugging: Log the POST data
        email = request.POST.get('email', '').strip()  # Use .strip() to remove extra spaces
        password = request.POST.get('password', '').strip()
        
        # Check if email and password are provided
        if not email or not password:
            print("Debug: Email or password is empty.")
            return render(request, "login.html", {"msg": "Email and Password are required."})
        
        # Query the database for the user
        s = "SELECT * FROM login WHERE username=%s"
        c.execute(s, (email,))
        user = c.fetchone()
        
        # Check if the user exists
        if not user:
            print(f"Debug: User with email {email} does not exist.")
            return render(request, "login.html", {"msg": "User does not exist."})
        
        # Check if the account is activated
        if user[3] != 1:  # Assuming `user[3]` is the status field
            print(f"Debug: User {email} account is not activated.")
            return render(request, "login.html", {"msg": "Your account is not activated."})
        
        # Check if the password matches
        if user[1] != password:  # Assuming `user[1]` is the password field
            print(f"Debug: Password mismatch for user {email}.")
            return render(request, "login.html", {"msg": "Invalid credentials."})
        
        # Log successful login
        print(f"Debug: User {email} logged in successfully.")
        
        # Set session and redirect based on role
        request.session["email"] = email
        if user[2] == "admin":  # Assuming `user[2]` is the role field
            return HttpResponseRedirect("/adminhome")
        elif user[2] == "user":
            return HttpResponseRedirect("/userpage")
        elif user[2] == "staff":
            return HttpResponseRedirect("/staffhome")
        else:
            print(f"Debug: User {email} has an unauthorized role.")
            return render(request, "login.html", {"msg": "You are not authorized to login."})
    
    return render(request, "login.html", {"msg": msg})

def register(request):
    msg = " "
    if request.method == "POST":  # Ensure the request method is POST
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        mobile = request.POST.get("phone", "").strip()
        password = request.POST.get("password", "").strip()
        cpwd = request.POST.get("cpassword", "").strip()
        
        # Check if all fields are filled
        if not name or not email or not mobile or not password or not cpwd:
            return render(request, "register.html", {"msg": "All fields are required."})
        
        # Check if passwords match
        if password != cpwd:
            return render(request, "register.html", {"msg": "Passwords do not match."})
        
        # Check if email is already registered
        s = "SELECT COUNT(*) FROM login WHERE username=%s"
        c.execute(s, (email,))
        col = c.fetchone()
        if col and col[0] > 0:  # Ensure the query result is valid
            return render(request, "register.html", {"msg": "Email is already registered."})
        
        try:
            # Hash the password before storing it
            hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            
            s = "INSERT INTO register(name, email, password, mobile) VALUES (%s, %s, %s, %s)"
            c.execute(s, (name, email, hashed_password.decode('utf-8'), mobile))
            db.commit()
            
            s = "INSERT INTO login(username, password, role, status) VALUES (%s, %s, %s, %s)"
            c.execute(s, (email, hashed_password.decode('utf-8'), 'user', 1))
            db.commit()
            msg = "Registration successful."
        except Exception as e:
            msg = f"Error: {str(e)}"
    return render(request, "register.html", {"msg": msg})


def adminhome(request):
    return render(request,"adminhome.html")


def staffregister(request):
    msg = " "
    if request.POST:
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        password = request.POST.get("password")
        cpwd = request.POST.get("cpassword")
        img = request.FILES.get('logo')
        if not name or not phone or not email or not password or not cpwd or not img:
            return render(request, "staffregister.html", {"msg": "All fields are required."})
        if password != cpwd:
            return render(request, "staffregister.html", {"msg": "Passwords do not match."})
        fs = FileSystemStorage()
        filename = fs.save(img.name,img)
        logo = fs.url(filename)

        s = "SELECT COUNT(*) FROM login WHERE username=%s"
        c.execute(s, (email,))
        col = c.fetchone()
        if col[0]:
            msg = "Email is already registered."
        else:
            try:
                s = "INSERT INTO staffregistration(name, phone, email, password, logo, status) VALUES (%s, %s, %s, %s, %s, %s)"
                c.execute(s, (name, phone, email, password, logo, 'Processing'))
                db.commit()
                s = "INSERT INTO login(username, password, role, status) VALUES (%s, %s, %s, %s)"
                c.execute(s, (email, password, 'staff', 0))
                db.commit()
                msg = "Staff registration successful."
            except Exception as e:
                msg = f"Error: {str(e)}"
    return render(request, "staffregister.html", {"msg": msg})

def userpage(request):
    return render(request,"userpage.html")
def staffhome(request):
    return render(request,"staffhome.html")
def viewstaff(request):
    s = "select * from staffregistration where status='Processing'"
    c.execute(s)

    x = c.fetchall()
    s = "select * from staffregistration where status='Approved'"
    c.execute(s)

    y = c.fetchall()
    return render(request,"viewstaff.html",{"x":x,"y":y})
def adminstaffapproval(request):
    email = request.GET.get("email")
    s = "update staffregistration set status ='Approved' where email='" + email + "'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "Updated"
        s = "update login set status =1 where username='" + email + "'"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "Updated"
            return HttpResponseRedirect("/viewstaff")
def staffdelete(request):
    email= request.GET.get("email")
    s = "delete staffregistration,login from staffregistration inner join login on staffregistration.email= login.username where username='" + email +"'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "deleted"
    return HttpResponseRedirect("/viewstaff")
def viewprofile(request):
    msg = " "
    email = request.session.get("email")
    s = "select * from staffregistration where email='" + email + "'"
    c.execute(s)
    x = c.fetchall()

    return render(request,"viewprofile.html",{"x":x})
def userprofile(request):
    msg = " "
    email = request.session.get("email")
    s = "select * from register where email='" + email +"'"
    c.execute(s)
    x = c.fetchall()
    return render(request,"userprofile.html",{"x":x})


def addcategory(request):
    msg = " "
    if request.POST:
        name = request.POST.get("name")
        description = request.POST.get("description")
        img = request.FILES.get('logo')
        if not name or not description or not img:
            return render(request, "addcategory.html", {"msg": "All fields are required."})
        fs = FileSystemStorage()
        filename = fs.save(img.name, img)
        logo = fs.url(filename)
        s = "insert into category(name,description,logo) values('" + name + "','" + str(description) + "','" + logo + "')"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "add successfully"
    return render(request,"addcategory.html",{"msg": msg})


def applyleave(request):
    email = request.session.get("email")
    msg = " "
    if request.POST:
        title = request.POST.get("name")
        msg = request.POST.get("email")
        logo = request.FILES.get('logo')
        if not title or not msg or not logo:
            return render(request, "applyleave.html", {"msg": "All fields are required."})
        fs = FileSystemStorage()
        filename = fs.save(logo.name, logo)
        logo = fs.url(filename)
        s = "insert into applyleave(sid,title,msg,logo,status) values((select sid from staffregistration where email='" + email + "'),'" + title + "','" + msg + "','" + logo + "','Processing')"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "add successfully"
        return HttpResponseRedirect("/staffhome")
    return render(request,"applyleave.html",{"msg": msg})
def viewcategory(request):
    s = "select * from category"
    c.execute(s)
    x = c.fetchall()
    return render(request,"viewcategory.html",{"x": x})
def adminviewcategory(request):
    s = "select * from category"
    c.execute(s)
    x = c.fetchall()
    return render(request,"adminviewcategory.html",{"x": x})
def addfooditems(request):
    msg = " "
    cid = request.GET.get("cid")
    if request.POST:
        name = request.POST.get("fname")
        description = request.POST.get("description")
        img = request.FILES['logo']
        fs = FileSystemStorage()
        filename = fs.save(img.name, img)
        logo = fs.url(filename)
        price = request.POST.get("price")
        s = "insert into addfooditems(cid,name,logo,description,price) values('" + str(cid) + "','" + str(name) + "','" + str(logo) + "','" + str(description) + "','" + str(price) +"')"

        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "add successfully"

    return render(request,"addfooditems.html",{"msg": msg})
def viewfooditems(request):
    cid = request.GET.get("cid")
    s = "select * from addfooditems where cid='" + str(cid) + "'"
    c.execute(s)
    x = c.fetchall()

    return render(request,"viewfooditems.html",{"x": x})
def reservation(request):
    msg = " "
    uemail = request.session.get("email")
    if request.POST:
        name = request.POST.get("name")
        email = request.POST.get("email")
        phno = request.POST.get("phone")
        persons = request.POST.get("no_of_persons")
        rdate = request.POST.get("bdate")
        rtime = request.POST.get("timepicker")
        fp = request.POST.get("fp")

        if fp == 'Yes':
            s = "insert into reservation(uid,name,email,phone,persons,bdate,btime,fp,pstatus)values((select uid from register where email = '" + uemail + "'),'" + name + "','" + email + "','" + phno + "','" + persons + "','" + str(rdate) + "','" + str(rtime) + "','" + fp + "','Not Paid')"
            print(email)
            try:
                c.execute(s)
                db.commit()
            except:
                msg = "error"
            else:
                msg = "Completed"

                return HttpResponseRedirect("/userviewfooditems")
        if fp == 'No':
            s = "insert into reservation(uid,name,email,phone,persons,bdate,btime,fp,pstatus)values((select uid from register where email = '" + uemail + "'),'" + str(name) + "','" + str(email) + "','" + str(phno) + "','" + str(persons) + "','" + str(rdate) + "','" + str(rtime) + "','" + str(fp) + "','Not Paid')"
            try:
                c.execute(s)
                db.commit()
            except:
                msg = "error"
            else:
                msg = "Completed"

                #request.session[rid] = rid

                return HttpResponseRedirect("/userpage")
    return render(request,"reservation.html",{"msg":msg})

# def view_cart(request):
#     if request.method == 'POST':
#         total = request.POST.get('total_price')
#         selected_items = request.POST.getlist('fooditems')
#         # You can also get quantities from the request using:
#         quantities = {}
#         for item_id in selected_items:
#             qty_key = f'quantity_{item_id}'
#             quantities[item_id] = int(request.POST.get(qty_key, 1))
#
#         print("Total price:", total)
#         print("Selected items:", selected_items)
#         print("Quantities:", quantities)
#
#             # Do something like store it in session or redirect to payment page
#         request.session['cart_total'] = total
#         request.session['cart_items'] = quantities
#     return HttpResponseRedirect('/payment')  # or render a payment template


def staffdeletefood(request):
    fid = request.GET.get("fid")
    s = "delete from addfooditems where fid ='" + str(fid) + "'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "deleted"
    return HttpResponseRedirect("/viewfooditems")
def staffupdatefood(request):
    fid = request.GET.get("fid")
    s = "update addfooditems set fid ='" + str(fid) + "'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "deleted"
    return HttpResponseRedirect("/viewfooditems")
def updatestafffooditems(request):
    return render(request,"updatestafffooditems.html")
def leavepage(request):
    s = "select * from applyleave,staffregistration where applyleave.status ='Processing' and staffregistration.sid = applyleave.sid"
    c.execute(s)
    x = c.fetchall()
    s = "select * from applyleave,staffregistration where applyleave.status ='Approved' and staffregistration.sid = applyleave.sid"
    c.execute(s)
    y = c.fetchall()
    s = "select * from applyleave,staffregistration where applyleave.status ='Cancel' and staffregistration.sid = applyleave.sid"
    c.execute(s)
    z = c.fetchall()
    return render(request,"leavepage.html",{"x": x,"y": y,"z":z})
def adminleaveapprove(request):
    leaveid = request.GET.get("leaveid")
    s = "update applyleave set status ='Approved' where leaveid='" + leaveid + "'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "Updated"
    return HttpResponseRedirect("/leavepage")
def admincancelleave(request):
    leaveid = request.GET.get("leaveid")
    s = "update applyleave set status ='Cancel' where leaveid='" + str(leaveid) + "'"
    try:
        c.execute(s)
        db.commit()
    except:
        msg = "error"
    else:
        msg = "Cancelled"
    return HttpResponseRedirect("/leavepage")
def leavestatus(request):
    email = request.session.get("email")
    s = "select * from applyleave,staffregistration where applyleave.status ='Processing' and staffregistration.sid = applyleave.sid and email='" + email + "'"
    c.execute(s)
    x = c.fetchall()
    s = "select * from applyleave,staffregistration where applyleave.status ='Approved' and staffregistration.sid = applyleave.sid  and email='" + email + "'"
    c.execute(s)
    y = c.fetchall()
    s = "select * from applyleave,staffregistration where applyleave.status ='Cancel' and staffregistration.sid = applyleave.sid  and email='" + email + "'"
    c.execute(s)
    z = c.fetchall()
    return render(request,"leavestatus.html",{"x": x,"y": y,"z":z})
def userviewreservation(request):
    email = request.session.get("email")
    s = "select * from reservation where  uid=(select uid from register where email='" + email + "')"
    c.execute(s)
    x = c.fetchall()
    return render(request,"userviewreservation.html",{"x": x})
def userviewfooditems(request):
    msg = " "
    email = request.session.get("email")
    rid = request.GET.get("rid")
    request.session[rid] = rid
    # Fetch all food items
    s = "select * from addfooditems"
    c.execute(s)
    x = c.fetchall()
    print(rid)
    # Fetch all categories
    s = "select categoryid, name from category"
    c.execute(s)
    y = c.fetchall()

    if request.method == 'POST':
        total_price = request.POST.get('total_price')
        fooditems = request.POST.getlist('fooditems')
        print(fooditems)
        data = ''
        for s1 in fooditems:
            #print(s1)
            s = "select name from addfooditems where fid='" + str(s1) + "'"
            c.execute(s)
            z = c.fetchall()
            #print(z)
            data = data + str(z) + " "
        print(data)

        fooditems_json = json.dumps(fooditems)  # ["1", "2", "3"]
        data_json = json.dumps(data)  # ["Pizza", "Burger", "Pasta"]
        print(fooditems_json)
        print(data_json)
        #s = "insert into foodbooking(uid,rid,pid,name,total,pstatus) values((select uid from register where email='" + email + "'),'" + str(rid) + "','" + fooditems_json + "','" + data_json + "','" + total_price + "','Not Paid')"
        try:
            c.execute("""
                INSERT INTO foodbooking (uid, rid, pid, name, total, pstatus)
                VALUES ((SELECT uid FROM register WHERE email = %s), %s, %s, %s, %s, 'Not Paid')
            """, [email, rid, fooditems_json, data_json, total_price])

            db.commit()
        except:
            msg = "error"
        else:
            msg = " submitted successfully."
            return HttpResponseRedirect("/userviewbookingdtls")
        print("Total price from frontend:", total_price)

        # Do something, e.g., store in session, DB, etc.
        return render(request, 'payment.html', {'total_price': total_price,"msg":msg})
        #return HttpResponseRedirect("/payment", {'total_price': total_price})

    else:

        # ftype = request.POST.get("fooditems")
        # print(ftype)
        # gtype = request.POST.getlist("fooditems")
        # print(gtype)
        # data = ''
        # for s1 in gtype:
        #     data = data + s1 + " "
        # print(data)
    # Pass both food items and categories to the template
        return render(request, "userviewfooditems.html", {"x": x, "y": y})
def userviewbookingdtls(request):
    email = request.session.get("email")
    s = "select * from foodbooking where uid=(select uid from register where email='" + email + "') and pstatus='Not Paid'"
    c.execute(s)
    z = c.fetchall()

    return render(request,"userviewbookingdtls.html",{"z":z})
def staffviewbooking(request):
    s = "select * from foodbooking,register where register.uid=foodbooking.uid"
    c.execute(s)
    z = c.fetchall()
    return render(request,"staffviewbooking.html",{"z":z})

def menus(request):
    s = "select * from category"
    c.execute(s)
    x = c.fetchall()
    return render(request, "menus.html", {"x": x})
def userviewmenus(request):
    cid = request.GET.get("cid")
    s = "select * from addfooditems where cid='" + str(cid) + "'"
    c.execute(s)
    x = c.fetchall()
    return render(request,"userviewmenus.html",{"x": x})

def forgotpassword(request):
    return HttpResponseRedirect("/send_otp_via_email")

def payment(request):
    msg = " "

    email = request.session.get("email")
    fbid = request.GET.get("fbid")
    s = "select rid from foodbooking where fbid='" + str(fbid) + "'"
    c.execute(s)
    x = c.fetchall()
    r = x[0]
    s = "select * from foodbooking where fbid='" + str(fbid) + "'"
    c.execute(s)
    x = c.fetchall()
    amount = x[0]
    if request.POST:
        cardtype = request.POST.get("cardtype")
        print(cardtype)
        cardnumber = request.POST.get("cardnumber")
        cvv = request.POST.get("cvv")
        amount = request.POST.get("amount")
        print(amount)
        print(cardnumber)
        print(cvv)
        # Validation for empty fields
        if not cardtype or not cardnumber or not cvv or not amount:
            return render(request, "payment.html", {"msg": "All fields are required."})

        # Validate card number format (16 digits)
        if not cardnumber.isdigit() or len(cardnumber) != 16:
            return render(request, "payment.html", {"msg": "Invalid card number. Must be 16 digits."})

        # Validate CVV format (3 digits)
        if not cvv.isdigit() or len(cvv) != 3:
            return render(request, "payment.html", {"msg": "Invalid CVV. Must be 3 digits."})

        # Validate amount (must be numerical and greater than 0)
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
        except ValueError:
            return render(request, "payment.html", {"msg": "Invalid amount. Must be a positive number."})

        # Insert payment into database
        s = "insert into payment(fbid,rid,uid,cardtype,cardnumber,cvv,amount)values('" + str(fbid) + "','" + str(r) + "',(select uid from register where email = '" + email + "'),'" + str(cardtype) + "','" + str(cardnumber) + "','" + str(cvv) + "','" + str(amount) + "')"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "Completed"
        s = "update reservation set pstatus ='Paid' where rid='" + str(r) + "'"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "Completed"
            s = "update foodbooking set pstatus ='Paid' where fbid='" + str(fbid) + "'"
            try:
                c.execute(s)
                db.commit()
            except:
                msg = "error"
            else:
                msg = "Completed"
            return HttpResponseRedirect("/userpage")
    return render(request,"payment.html",{"msg": msg,"x": x })
def paymentdetails(request):
    email = request.session.get("email")
    s = "select * from payment,register,reservation,foodbooking where payment.fbid=foodbooking.fbid and reservation.rid=foodbooking.rid and register.uid=foodbooking.uid and register.uid=(select uid from register where email='" + email + "')  "
    c.execute(s)
    x = c.fetchall()
  
    return render(request,"paymentdetails.html",{"x": x})
def orderdetails(request):
    email = request.session.get("email")
    s = "select * from reservation,register where reservation.rid=register.uid"
    c.execute(s)
    x = c.fetchall()
    return render(request,"orderdetails.html",{"x": x})
def afeedback(request):
    msg = " "
    email = request.session.get("email")
    if request.POST:
        name = request.POST.get("name")
        feedback = request.POST.get("feedback")
        rating = request.POST.get("rating")

        s = "insert into feedback(uid,name,feedback,rating) values((select uid from register where email='" + email + "'),'" + str(name) + "','" + feedback + "','" + rating + "')"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "error"
        else:
            msg = "Feedback submitted successfully."
            return HttpResponseRedirect("/userpage")
    return render(request,"afeedback.html",{"msg": msg})
def viewfeedback(request):
    s = "select * from feedback"
    c.execute(s)
    x = c.fetchall()
    return render(request,"viewfeedback.html",{"x": x})
def adminstaffviewsalary(request):
    sid = request.GET.get("sid")
    s = "select * from salary where sid ='" + sid + "'"
    c.execute(s)
    x = c.fetchall()
    return render(request,"adminstaffviewsalary.html", {"x": x})
def adminstaffaddsalary(request):
    msg = " "
    sid = request.GET.get("sid")
    if request.POST:
        sdate = request.POST.get("sdate")
        samount = request.POST.get("amount")
        s = "insert into salary(sid,sdate,samount) values('" + str(sid) + "','" + str(sdate) + "','" + str(samount) + "')"
        try:
            c.execute(s)
            db.commit()
        except:
            msg = "Error"
        else:
            msg = "Registration Succesfull"
            return HttpResponseRedirect("/adminhome")
    return render(request,"adminstaffaddsalary.html",{"msg": msg})
def staffviewsalary(request):
    email = request.session.get("email")
    s = "select * from salary,staffregistration where staffregistration.sid=salary.sid and salary.sid=(select sid from staffregistration where email='" + email + "')"
    c.execute(s)
    x = c.fetchall()
    return render(request,"staffviewsalary.html", {"x": x})

