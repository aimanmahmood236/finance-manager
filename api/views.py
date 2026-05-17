from django.shortcuts import render
from Trial.forms import UsersForm
def home_view(request,):
    return render(request,'home.html')

def sales_list_view(request):
    return render(request,'sales_list.html')

def add_users_view(request):
    if request.method == "POST":
        users_form =UsersForm(request.POST)

        if users_form.is_valid():
            users_form.save()

    else:
        users_form = UsersForm()

    context = {
        'form':users_form,

    }
    return render(request,"add_users.html",context)
# Create your views here.
