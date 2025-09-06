from django.shortcuts import render
from django.shortcuts import render, redirect

def visit_counter(request):
    
    count = request.session.get('visit_count', 0)
    count += 1
    request.session['visit_count'] = count

    return render(request, 'counter.html', {'count': count})

def login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        request.session['username'] = username
        return redirect('welcome')
    return render(request, 'login.html')

def welcome(request):
    username = request.session.get('username', 'Guest')
    return render(request, 'welcome.html', {'username': username})

def logout(request):
    request.session.flush()  # Clear all session data
    return redirect('login')
