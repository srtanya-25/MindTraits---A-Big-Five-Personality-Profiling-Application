from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Question, UserResponse, PersonalityResult
from .serializers import QuestionSerializer, ResponseSerializer, ResultSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from rest_framework.viewsets import GenericViewSet
from rest_framework.mixins import ListModelMixin, CreateModelMixin, RetrieveModelMixin
from django.views.decorators.csrf import csrf_protect

# SIGNUP VIEW
@csrf_protect
def signup_view(request):

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)   # auto login after signup
            return redirect("questionnaire", page=1)

    else:
        form = UserCreationForm()

    return render(request, "profiling/signup.html", {"form": form})

# LOGIN VIEW
def login_view(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("questionnaire", page=1)
        else:
            return render(request, "profiling/login.html", {"error": "Invalid credentials"})

    return render(request, "profiling/login.html")


# QUESTIONNAIRE VIEW
@login_required
def questionnaire_view(request, page=1):

    questions = Question.objects.all().order_by('id')

    paginator = Paginator(questions, 10)
    page_obj = paginator.get_page(page)

    # Get saved answers from session
    answers = request.session.get("answers", {})

    if request.method == "POST":

        # Save answers of current page
        for q in page_obj:
            value = request.POST.get("q{}".format(q.id))
            if value:
                answers[str(q.id)] = value

        request.session["answers"] = answers

        # FINAL SUBMIT (only last page)
        if "final_submit" in request.POST:

            scores = {'O':0,'C':0,'E':0,'A':0,'N':0}

            for q in questions:
                ans = answers.get(str(q.id))

                if ans is None:
                    return redirect("questionnaire", page=1)

                ans = int(ans)

                UserResponse.objects.create(
                    user=request.user,
                    question=q,
                    score=ans
                )

                scores[q.trait] += ans


           
            PersonalityResult.objects.create(
                user=request.user,
                openness=scores['O'],
                conscientiousness=scores['C'],
                extraversion=scores['E'],
                agreeableness=scores['A'],
                neuroticism=scores['N']
            )

            request.session["scores"] = scores
            del request.session["answers"]

            return redirect("result")

        # Otherwise go to next/previous page
        next_page = int(request.POST.get("next_page"))
        return redirect("questionnaire", page=next_page)

    # Attach saved answers for display
    for q in page_obj:
        q.saved_answer = answers.get(str(q.id))

    return render(request, "profiling/questionnaire.html", {
        "page_obj": page_obj
    })

@login_required
def result_view(request):

    scores = request.session.get("scores")

    # If no result exists, go back to questionnaire
    if not scores:
        return redirect("questionnaire", page=1)

    return render(request, "profiling/result.html", {"scores": scores})

# LOGOUT VIEW
def logout_view(request):
    logout(request)
    return redirect("login")
    
class QuestionViewSet(ListModelMixin,CreateModelMixin,GenericViewSet):

    queryset = Question.objects.all()
    serializer_class = QuestionSerializer

    filter_backends = [
        DjangoFilterBackend,
        SearchFilter,
        OrderingFilter
    ]

    filterset_fields = ['trait']      
    search_fields = ['text']          
    ordering_fields = ['id', 'trait']


class ResponseViewSet(ListModelMixin,CreateModelMixin,GenericViewSet):

    queryset = UserResponse.objects.all()
    serializer_class = ResponseSerializer


class ResultViewSet(ListModelMixin,RetrieveModelMixin,GenericViewSet):

    queryset = PersonalityResult.objects.all()
    serializer_class = ResultSerializer

def home_view(request):
    return render(request, "profiling/home.html")

def about_view(request):
    return render(request, "profiling/about.html")

def bigfive_view(request):
    return render(request, "profiling/bigfive.html")
