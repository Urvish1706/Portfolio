from django.db import models

class Hero(models.Model):
    greeting = models.CharField(max_length=100)
    name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    short_description = models.TextField()

    profile_image = models.ImageField(upload_to="hero/")

    hero_background = models.ImageField(
        upload_to="hero/background/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name

class About(models.Model):
    title = models.CharField(max_length=150)

    career_objective = models.TextField()

    introduction = models.TextField()

    experience_years = models.PositiveIntegerField(default=0)

    completed_projects = models.PositiveIntegerField(default=0)

    happy_clients = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.title

class Education(models.Model):

    degree = models.CharField(max_length=200)

    institute = models.CharField(max_length=200)

    year = models.CharField(max_length=50)

    percentage = models.CharField(max_length=50)

    description = models.TextField(blank=True)

    def __str__(self):
        return self.degree

class Experience(models.Model):

    company = models.CharField(max_length=200)

    designation = models.CharField(max_length=200)

    duration = models.CharField(max_length=100)

    description = models.TextField()

    current = models.BooleanField(default=False)

    def __str__(self):
        return self.company

CATEGORY = (

("Language","Language"),

("Frontend","Frontend"),

("Backend","Backend"),

("Database","Database"),

("Tools","Tools"),

)

class Skill(models.Model):

    name = models.CharField(max_length=100)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY
    )

    percentage = models.PositiveIntegerField()

    icon = models.CharField(
        max_length=100,
        help_text="Font Awesome Class"
    )

    def __str__(self):
        return self.name

class Resume(models.Model):
    file = models.FileField(upload_to='resume/')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.file.name

class SocialLink(models.Model):

    platform = models.CharField(max_length=100)

    icon = models.CharField(max_length=100)

    url = models.URLField()

    def __str__(self):
        return self.platform

class ContactMessage(models.Model):

    name = models.CharField(max_length=100)

    email = models.EmailField()

    subject = models.CharField(max_length=200)

    message = models.TextField()

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Project(models.Model):

    CATEGORY = (
        ("Web", "Web"),
        ("Python", "Python"),
        ("Django", "Django"),
        ("Desktop", "Desktop"),
    )

    title = models.CharField(max_length=200)

    slug = models.SlugField(unique=True)

    category = models.CharField(
        max_length=30,
        choices=CATEGORY
    )

    image = models.ImageField(upload_to="projects/")

    short_description = models.CharField(max_length=250)

    description = models.TextField()

    technologies = models.CharField(max_length=300)

    github = models.URLField(blank=True)

    live_demo = models.URLField(blank=True)

    featured = models.BooleanField(default=False)

    created = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        """Return comma-separated technologies as a trimmed list for display."""
        return [tech.strip() for tech in self.technologies.split(",") if tech.strip()]

    @property
    def technology_list(self):
        """Alias for tech_list."""
        return self.tech_list

class Certificate(models.Model):

    title = models.CharField(max_length=200)

    organization = models.CharField(max_length=200)

    certificate = models.ImageField(
        upload_to="certificates/"
    )

    file = models.FileField(
        upload_to="certificates/files/",
        blank=True,
        null=True
    )

    def __str__(self):
        return self.title

