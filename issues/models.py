from django.db import models


class Reporter(models.Model):
    """A person who files issues."""
    name = models.CharField(max_length=255)
    email = models.EmailField()
    team = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Issue(models.Model):
    """A bug report or task filed by a Reporter."""
    
    STATUS_CHOICES = [
        ('open', 'Open'),
        ('in_progress', 'In Progress'),
        ('resolved', 'Resolved'),
        ('closed', 'Closed'),
    ]
    
    PRIORITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]
    
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='open')
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='medium')
    reporter = models.ForeignKey(Reporter, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
