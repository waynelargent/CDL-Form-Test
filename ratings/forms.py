from django import forms 
from . import models 

class CreatePreInspect(forms.ModelForm): 
    class Meta: 
        model = models.PreInspect
        fields = ['student','rating_date','training_hours','engine', 'incab_exterior_lights', 'brake_tests', 'truck_side', 'coupling_area', 'drives_fith_wheel', 'trailer_side', 'trailer_tandem', 'rear_of_trailer', 'student_approval', 'instructor_approval']
        widgets = {
            'rating_date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'}, 
                format='%Y-%m-%d'
            ),
        }

class CreateNarrative(forms.ModelForm):
    class Meta:
        model = models.Narrative
        fields = ['student','instructor', 'narrative','student_approval', 'instructor_approval']