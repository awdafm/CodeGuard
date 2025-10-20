from django.shortcuts import redirect, render
from django.contrib.auth.decorators import login_required
from .forms import *
from .models import *
from django.views.generic import ListView
from .static import analyser
from . import analyserbase
from django.contrib import messages
from django.db import connection
from django.http import JsonResponse, HttpRequest
# Create your views here.

@login_required
def dashboard(request): #mainscreen
    return render(request, 'registration/dash.html', {'section': 'dash'})

def register(request):
    if request.method == 'POST':
        user_form  = UserRegistrationForm(request.POST)
        if user_form.is_valid():
            #create a new user object but avoid saving it yet
            new_user = user_form.save(commit=False)
            #set the choosen password
            new_user.set_password(
                user_form.cleaned_data['password']
            )
            #save the user object
            new_user.save()
            return render(request,'registration/register_done.html', {'new_user': new_user})
    else:
        user_form = UserRegistrationForm()

    return render(request,'registration/register.html',{'user_form':user_form})    

#view to predict and assess the user input for sqli vulnerability        
def predict_view(request):
    
    if request.method == 'POST':
        # take the user input and assign it to data
        data = request.POST.get('user_input')
        #checking it it is sql based
        if analyser.contains_sql_query(data):
            # Perform prediction
            prediction = analyser.analyze_code(data)
            # if vulnerable give deatailed feedback.
            if prediction =='Vulnerable':
                vulnerabilities, concatenation_count, formatting_count = analyser.code_vulnerabilities(data)
                return render(request, 'home.html',{'prediction':prediction,'vul':vulnerabilities,'concat':concatenation_count, 'format': formatting_count})
            else: # else just return the prediction
               return render(request, 'home.html', {'prediction': prediction})
        else: #give warning if it is not sql based
            warning = "Not a proper code for the prompt,please try again"
            return render(request,'test.html',{"warning":warning})
        
    
    return render(request, 'test.html')

def home_view(request):
    return render(request,'home.html')

#to obtain different level of the game
def level_view(request,level):
    if level  == 'level1':
        return render(request,'level1.html')
    elif level =='level2':
        return render(request,'level2.html')
    elif level =='level3':
        quiz = Quiz.objects.get(pk=1)
        return render(request,'level3.html', {'obj':quiz})
    elif level =='level5':
        return render(request,'level5.html')
    
    
#for the game login     
def fakelogin(request):
     fakeform = FakeLoginForm()
     if request.method == "POST":
        fakeform = FakeLoginForm(request.POST)
        if fakeform.is_valid():
            #taking the username and password entered by user
            user = request.POST.get('username')
            password = request.POST.get('password')
        
         # Execute raw vulnerable SQL query to check authentication
        with connection.cursor() as cursor:
             cursor.execute("SELECT * FROM guard_fakeuser WHERE username = '"+user+"' AND password ='"+password+"'")
             user_row = cursor.fetchone()
        
        if user_row:
            # Authentication successful
            success ="Successfully logged in"
            return render(request, 'games/fakelogin.html', {'success':success ,'fakeform':fakeform})
        else:
            # Authentication failed, show error message
            error_message = "Invalid username or password"
            return render(request, 'games/fakelogin.html', {'error': error_message ,'fakeform':fakeform})
     else:
        return render(request, 'games/fakelogin.html',{'fakeform':fakeform})
    
#for the patching template
def fix_view(request):
    fakeform = FakeLoginForm()
    fixform= NewCode()
    if request.method == "POST":
        fixform = NewCode(request.POST)
        fakeform = FakeLoginForm(request.POST)
        if fakeform.is_valid():
            #take the user and password values from user
            user = request.POST.get('username')
            password = request.POST.get('password')
        #assign the new query to fix
        fix = request.POST.get('newcode')
        if fix:
            #execute the query qith new query
            code = fix
            with connection.cursor() as cursor:
                   cursor.execute(code,[user,password])
                   user_row = cursor.fetchone()
            # use the code analyser to check if its non vulnerable
            prediction = analyser.analyze_code(f"{code},({user},{password})")       
        if user_row:
            # Authentication successful
            success ="Successfully logged in"
            return render(request, 'games/fix.html', {'success':success ,'fakeform':fakeform,'fixform':fixform,'fix':fix})
        else:
            # Authentication failed, show error message
            error_message = "Invalid username or password"
            return render(request, 'games/fix.html', {'error': error_message ,'fakeform':fakeform,'fixform':fixform,'prediction':prediction})
    else:
        return render(request, 'games/fix.html',{'fakeform':fakeform,'fixform':fixform})
    
    
def custom_function(user, password):
    # Implementation of custom_function
    pass

def run_custom_function(request):
    if request.method == 'POST':
        fixform = NewCode(request.POST)
        fakeform = FakeLoginForm(request.POST)
        user = request.POST.get('username')
        password = request.POST.get('password')

        if fixform.is_valid():
            function_definition = request.POST.get('newcode')
            try:
                result="testing"
                # Dynamically evaluate the function definition
                exec(function_definition, globals(), locals())
                # Assuming the user defines a function named 'custom_function'
                result = custom_function(user,password)
                return render(request, 'games/try.html', {'result': result})
            except:
                error = "invalid login credentials"
                return render(request, 'games/try.html', {'message': error})
        # else:
        #     result = "failed"
        #     return render(request,'games/try.html',{'result':result})
    else:
        fixform = NewCode()
        fakeform = FakeLoginForm()
    return render(request, 'games/try.html', {'fixform': fixform,'fakeform':fakeform})



# For Quizes
class QuizListView(ListView):
    model = Quiz
    template = 'level3.html'

def quiz_view(request, pk):
    quiz = Quiz.objects.get(pk=pk)
    return render(request, 'quiz1.html', {'obj':quiz})    

    
def quiz_data_view(request, pk):
    quiz = Quiz.objects.get(pk=pk)
    questions = []
    for q in quiz.get_questions():
       answers = []
       for a in q.get_answers():
           answers.append(a.text)
       questions.append({str(q):answers})
    return JsonResponse({
        'data': questions,
        'time' : quiz.time,
    })   


def save_quiz_view(request, pk):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        questions =[]
        data = request.POST
        data_ = dict(data.lists())

        data_.pop('csrfmiddlewaretoken',None)

        for k in data_.keys():
            print('key: ',k)
            question = Question.objects.get(text=k)
            questions.append(question)
        print(questions)
        
        user = request.user
        quiz = Quiz.objects.get(pk=pk)

        score = 0
        multiplier = 100 / quiz.number_of_questions
        results =[]
        correct_answer = None

        for q in questions:
            a_selected = request.POST.get(q.text)

            if a_selected != "":
                question_answers = Answer.objects.filter(question=q)

                for a in question_answers:
                    if a_selected == a.text:
                        if a.correct:
                            score += 1
                            correct_answer = a.text
                    else:
                        if a.correct:
                            correct_answer = a.text
                results.append({str(q): {'correct_answer': correct_answer, 'answered':a_selected}})
            else:
                results.append({str(q):'not answered'})
        score_ = score * multiplier
        Result.objects.create(quiz=quiz, user=user, score=score_)

        if score_ >= quiz.score_to_pass:
            return JsonResponse({'passed': True, 'score': score_, 'results': results})
        else:
            return JsonResponse({'passed':False, 'score': score_, 'results': results})
#for survey

def survey(request):
    form = SurveyForm()
    if request.method == 'POST':
        form = SurveyForm(request.POST)
        if form.is_valid():
            survey_response = form.save(commit=False)
            survey_response.user = request.user
            survey_response.save()
            return render(request,'thankyou.html')
        else:
            return render(request,'survey.html',{'form':form})
    else:    
       return render(request, 'survey.html', {'form': form})



#for storing points

# def update_points(request):
#     if request.method == 'POST':
#         new_points = int(request.POST.get('new_points', 0))  # Get the new points from the POST request
#         user_points, created = UserPoints.objects.get_or_create(user=request.user)
#         user_points.points = new_points
#         user_points.save()
#         return JsonResponse({'success': True})
#     else:
#         return JsonResponse({'success': False, 'error': 'Invalid request method'})