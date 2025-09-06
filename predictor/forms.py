# predictor/forms.py
from django import forms

class DiabetesForm(forms.Form):
    pregnancies = forms.IntegerField(min_value=0, label='Pregnancies')
    glucose = forms.FloatField(min_value=0, label='Glucose')
    bloodpressure = forms.FloatField(min_value=0, label='Blood Pressure')
    skinthickness = forms.FloatField(min_value=0, label='Skin Thickness')
    insulin = forms.FloatField(min_value=0, label='Insulin')
    bmi = forms.FloatField(min_value=0, label='BMI')
    dpf = forms.FloatField(min_value=0, label='Diabetes Pedigree Function')
    age = forms.IntegerField(min_value=0, label='Age')
