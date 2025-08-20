from django.db import models
from cloudinary.models import CloudinaryField
from django.conf import settings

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
    landscape_video = CloudinaryField(resource_type='video',verbose_name='Landscape Video', folder=settings.CLOUDINARY_FOLDERS['works_video'])
    portrait_video = CloudinaryField(resource_type='video',verbose_name='portrait Video', folder=settings.CLOUDINARY_FOLDERS['works_video'])
    
    # Images
    landscape_image = CloudinaryField(resource_type='image',verbose_name='landscape image', folder=settings.CLOUDINARY_FOLDERS['works_image'])
    portrait_image1 = CloudinaryField(resource_type='image',verbose_name='pimage1', folder=settings.CLOUDINARY_FOLDERS['works_image'])
    portrait_image2 = CloudinaryField(resource_type='image',verbose_name='pimage2', folder=settings.CLOUDINARY_FOLDERS['works_image'])
    portrait_image3 = CloudinaryField(resource_type='image',verbose_name='pimage3', folder=settings.CLOUDINARY_FOLDERS['works_image'])
    # List items for tech used
    tech_used = models.JSONField(default=list,help_text="Enter a list of 5 feature strings") #Store lists of items

    def __str__(self):
        return self.name

class Team(models.Model):
    name = models.CharField(max_length=100)
    image = CloudinaryField('image', folder=settings.CLOUDINARY_FOLDERS['team'])
    title = models.CharField(max_length=200)

    def __str__(self):
        return self.name
    

class Customers(models.Model):
    name = models.CharField(max_length=250)
    logo = CloudinaryField('image', folder= 'customer_images')

    def __str__(self):
        return self.name

class Expertise(models.Model):

    SECTION_CHOICES = [
        ("whatwedo", "What We Do"),
        ("design", "Design"),
        ("technologies", "Technologies"),
        ("category", "Category"),
    ]

    section = models.CharField(
        max_length=50,
        choices=SECTION_CHOICES,
        default="whatwedo"
    )
    name = models.CharField(max_length=255)
    quote = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    sub_title1 = models.CharField(max_length=255)
    sub_title2 = models.CharField(max_length=255)

    description = models.TextField()
    sub_description1 = models.TextField()
    sub_description2 = models.TextField()

    image_l = CloudinaryField(resource_type='image',verbose_name='image_l', folder=settings.CLOUDINARY_FOLDERS['expertise'])
    image_p1 = CloudinaryField(resource_type='image',verbose_name='portrait image1', folder=settings.CLOUDINARY_FOLDERS['expertise'])
    image_p2 = CloudinaryField(resource_type='image',verbose_name='portrait image2', folder=settings.CLOUDINARY_FOLDERS['expertise'])

    def __str__(self):
        return self.name 




class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"



        