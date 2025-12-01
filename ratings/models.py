from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

# Create your models here.

class PreInspect(models.Model):
    # The new student field
    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        # This is the magic filter
        limit_choices_to={'groups__name': 'students'},
        related_name='student_preinspect'
    )
    instructor = models.ForeignKey(User, 
        on_delete=models.CASCADE, 
        default=None, 
        related_name='instructor_preinspect'
    )
    rating_date = models.DateField(default=timezone.now)
    training_hours = models.FloatField()
    engine = models.PositiveIntegerField()
    incab_exterior_lights = models.PositiveIntegerField()
    brake_tests = models.PositiveIntegerField()
    truck_side = models.PositiveIntegerField()
    coupling_area = models.PositiveIntegerField()
    drives_fith_wheel = models.PositiveIntegerField()
    trailer_side = models.PositiveIntegerField()
    trailer_tandem = models.PositiveIntegerField()
    rear_of_trailer = models.PositiveIntegerField()
    instructor_approval = models.BooleanField(default=False)
    student_approval = models.BooleanField(default=False)
    
    def __str__(self):
        # This will return something like "John Smith"
        return f"{self.student.first_name} {self.student.last_name}"

class Narrative(models.Model):
    student = models.CharField(max_length=75)
    instructor = models.CharField(max_length=75)
    # instructor = models.ForeignKey(instructor, on_delete=models.CASCADE, default=None)
    date = models.DateTimeField(auto_now_add=True)
    narrative = models.TextField()
    instructor_approval = models.BooleanField(default=False)
    student_approval = models.BooleanField(default=False)

    def __str__(self):
        return self.student