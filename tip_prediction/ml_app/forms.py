from django import forms

class TipPredictionForm(forms.Form):
    DAYS = [
        ('Thur', 'Thursday'),
        ('Fri', 'Friday'),
        ('Sat', 'Saturday'),
        ('Sun', 'Sunday'),
    ]
    
    TIME_CHOICES = [
        ('Lunch', 'Lunch'),
        ('Dinner', 'Dinner'),
    ]
    
    SEX_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
    ]
    
    SMOKER_CHOICES = [
        ('Yes', 'Yes'),
        ('No', 'No'),
    ]
    
    total_bill = forms.FloatField(
        label='Total Bill ($)',
        min_value=0.01,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 50.00'})
    )
    sex = forms.ChoiceField(
        choices=SEX_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    smoker = forms.ChoiceField(
        choices=SMOKER_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    day = forms.ChoiceField(
        choices=DAYS,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    time = forms.ChoiceField(
        choices=TIME_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    size = forms.IntegerField(
        label='Party Size',
        min_value=1,
        max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Number of people'})
    )