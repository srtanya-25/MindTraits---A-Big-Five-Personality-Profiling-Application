from django.db import models

# Create your models here.

from django.contrib.auth.models import User #inbuilt user table for login, we use it instaed of creating our own
#we can link response to users
#allows to use existing user table
#django.contrib.auth is a builtin app contains user model, permission, login system
#we dont create user_table manually its done by django


class Question(models.Model): #Model is base class for creating database tables, database table blueprint, adds Columns/Field types
    #id auto created
    #one to many relationships, 1 user multiple questions response
    #MIGRATION = Process of creating/updating database tables based on models.py
    #makemigrations: creates migration file(blueprint of changes)
    #migrate: actually creates tablesin database
    #sqlite is a lightweight database system, instead of using server it stores everything in one file

    TRAIT_CHOICES = [
        ('O', 'Openness'),
        ('C', 'Conscientiousness'),
        ('E', 'Extraversion'),
        ('A', 'Agreeableness'),
        ('N', 'Neuroticism'),
    ]

    text = models.TextField()
    trait = models.CharField(max_length=1, choices=TRAIT_CHOICES) #max_length=1 bcz we store single letter code to save database space

    def __str__(self):
        return self.text


class UserResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    #Links respond to a particular question
    score= models.IntegerField() #stores users selected rating (1-5)

    #CASCADE is when parent is deleted, even the child will be deleted.
    #Foreign Key= relationship between tables
    #on_delete = models.CASCADE means all the respones are auto deleted.

    def __str__(self):
        return f"{self.user} - {self.question.text} ({self.score})"
    '''to create table we run migrations, tells django to execute the database one by one, 
    if we update anything in models.py it will auto update in database'''
    '''sqlite is a lightwieght database which stores the data stored in a file 
    instead of a server as it is a small project; tables, data, indexes exists'''

class PersonalityResult(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    openness = models.IntegerField()
    conscientiousness = models.IntegerField()
    extraversion = models.IntegerField()
    agreeableness = models.IntegerField()
    neuroticism = models.IntegerField()

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} Result"