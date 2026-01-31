from django.shortcuts import render,HttpResponse
from .models import custumer,booking
from django.shortcuts import redirect
from .forms import custumerform
from django.contrib import messages
# Create your views here.

def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def registration(request):
    return render(request, "registration.html")

from django.contrib import messages
from django.shortcuts import redirect

def saveform(request):
    if request.method == "POST":
        nm = request.POST.get("name")
        cn = request.POST.get("contact")
        em = request.POST.get("email")
        ps = request.POST.get("password")

        # ✅ check email already exists
        if custumer.objects.filter(email=em).exists():
            messages.error(request, "Email already registered ❌ Please login")
            return redirect('login')

        # ✅ save new user
        custumer.objects.create(
            name=nm,
            contact=int(cn),
            email=em,
            password=ps
        )

        messages.success(request, "Registration Successful ✅ Please login")

        # 🔁 if user came from Book Now, go back to same bike
        bike_name = request.session.get('bike_name')
        if bike_name:
            return redirect('bike_detail', bike_name=bike_name)

        return redirect('login')

    return HttpResponse("Invalid Request ❌")


def viewcustomer(request):
    data = custumer.objects.all()  #select*from custumer
    return render(request,"viewcustomer.html",{'data':data})

def deletecid(request,id):
    custumer.objects.get(id=id).delete()
    return redirect("viewcustomer")

def multipledelete(request):
    if request.method=="POST":
        ids=request.POST["ids"]
        print(ids)
        for i in ids:
            custumer.objects.filter(id=int(i)).delete()
        return HttpResponse("Done")
    else:
        return HttpResponse("fail")
    

def login(request):
    return render(request,"login.html")


def logincheck(request):
    if request.method == "POST":
        em = request.POST.get("email")      
        ps = request.POST.get("password")   

        data=custumer.objects.filter(email=em, password=ps)

        if data:
            request.session["name"] = em
            messages.success(request,"Login Successfully")
            return redirect("/dashboard")
        else:
            messages.warning(request,"Login Fail")
            return redirect("/login")
    return render(request,"login.html")

        
def dashboard(request):
    return render(request,"dashboard.html")

def logout(request):
    del request.session["username"]
    messages.success(request,"Logout Successfully")
    return redirect("/login")

def fileupload(request):
    return render(request,"fileupload.html")

def filesave(request):
    if request.method=="POST":
       bn= request.POST["bikename"]
       cn= request.POST["custumername"]
       ph= request.FILES["photo"]

       s=booking(bikename=bn,custumername=cn,photo=ph)
       s.save()

       return HttpResponse("Fileuploaded  Successfully")
    else:
        return HttpResponse("fail")
    

def form(request):
    c= custumerform()
    return render(request,"form.html",{'form':c})
        
from django.shortcuts import render

def bike_list(request):
    bikes=[
        {
            "slug":"activa",
            "name":"activa",
            "price":350,
            "image":"images/activa.jpeg"
        }
    ]
    return render(request, "bike_list.html")

def bike_detail(request, bike_slug):
    
    bikes ={
        "activa": {
            "name": "Activa 6G",
            "price": 300,
            "cc": "110cc",
            "image": "images/activa.jpeg",

            "description": "Best scooter for city"
        },
        "jupiter": {
            "slug": "jupiter",
            "name": "TVS Jupiter",
            "price": 300,
            "image": "images/jupiter.jpg",
        },
       "dio": {
            "slug": "dio",
            "name": "Honda Dio",
            "price": 320,
            "image": "images/dio.jpg",
        },
        "shine": {
            "slug": "shine",
            "name": "Honda Shine",
            "price": 400,
            "image": "images/shine.jpeg",
        },
       "ktm": {
            "slug": "ktm",
            "name": "KTM Duke",
            "price": 700,
            "image": "images/ktm.jpg",
        },
        "mt15": {
            "slug": "mt15",
            "name": "Yamaha MT-15",
            "price": 650,
            "image": "images/mt15.jpeg",
        },
        "burgman": {
            "slug": "burgman",
            "name": "Suzuki Burgman",
            "price": 380,
            "image": "images/burgman.jpg",
        }
    }

    bike = bikes.get(bike_slug)
    if not bike:
        return HttpResponse("Bike not found")

    return render(request, "bike_detail.html", {"bike": bike})

   

def check_login(request, bike_name):
    # Agar user login hai (aap session me "name" set kar rahe ho)
    if request.session.get("name"):
        return redirect('bike_detail', bike_name=bike_name)
    else:
        # bike name session me store
        request.session['bike_name'] = bike_name
        return redirect('registration')
    