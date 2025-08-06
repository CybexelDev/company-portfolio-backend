from django.db import models

# Create your models here.
class Works(models.Model):
    CATEGORY_CHOICES = [
        ("webdevelopment", "Web Development"),
        ("appdevelopment", "App Development"),
        ("uiuxdesign", "UI UX Design"),
        ("graphicdesign", "Graphic Design"),
        ("digitalmarketing", "Digital Marketing"),
    ]
    name = models.CharField(max_length=150)
    full_name = models.CharField(max_length=200)
    category = models.CharField(max_length=200, choices=CATEGORY_CHOICES, default="webdevelopment")
    link = models.URLField(blank=True)
    description = models.TextField()
    # videos
    landscape_video = models.FileField(upload_to="videos/",null=True,blank=True)
    portrait_video = models.FileField(upload_to="videos/", null=True, blank=True)
    # Images
    landscape_image = models.ImageField(upload_to="images/works/",)
    portrait_image1 = models.ImageField(upload_to="images/works/",)
    portrait_image2 = models.ImageField(upload_to="images/works/",)
    portrait_image3 = models.ImageField(upload_to="images/works/",)
    # List items for tech used
    tech_used = models.JSONField(default=list,help_text="Enter a list of 5 feature strings") #Store lists of items

    def __str__(self):
        return self.name

class Team(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="images/team/",)
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    

class Customers(models.Model):
    name = models.CharField(max_length=250)
    logo = models.ImageField(upload_to="images/customers/")

    def __str__(self):
        return self.name

class Expertise(models.Model):
    name = models.CharField(max_length=255)
    quote = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    sub_title1 = models.CharField(max_length=255)
    sub_title2 = models.CharField(max_length=255)

    description = models.TextField()
    sub_description1 = models.TextField()
    sub_description2 = models.TextField()

    image_l = models.ImageField(upload_to='images/expertise/',)
    image_p1 = models.ImageField(upload_to='images/expertise/',)
    image_p2 = models.ImageField(upload_to='images/expertise/',)

    def __str__(self):
        return self.name