from rest_framework import serializers
from .models import Works,Customers,Team, Expertise, Contact


class WorkSerializer(serializers.ModelSerializer):
    landscape_video = serializers.SerializerMethodField()
    portrait_video = serializers.SerializerMethodField()
    landscape_image = serializers.SerializerMethodField()
    portrait_image1 = serializers.SerializerMethodField()
    portrait_image2 = serializers.SerializerMethodField()
    portrait_image3 = serializers.SerializerMethodField()

    class Meta:
        model = Works
        fields = [
            'id', 'name', 'full_name', 'category', 'link', 'description',
            'landscape_video', 'portrait_video',
            'landscape_image', 'portrait_image1', 'portrait_image2', 'portrait_image3',
            'tech_used',
        ]

    def get_landscape_video(self, obj):
        return self._get_full_url(obj.landscape_video)

    def get_portrait_video(self, obj):
        return self._get_full_url(obj.portrait_video)

    def get_landscape_image(self, obj):
        return self._get_full_url(obj.landscape_image)

    def get_portrait_image1(self, obj):
        return self._get_full_url(obj.portrait_image1)

    def get_portrait_image2(self, obj):
        return self._get_full_url(obj.portrait_image2)

    def get_portrait_image3(self, obj):
        return self._get_full_url(obj.portrait_image3)

    def _get_full_url(self, file_field):
        request = self.context.get("request")
        if file_field and hasattr(file_field, "url"):
            return request.build_absolute_uri(file_field.url)
        return None


class CustomerSerializer(serializers.ModelSerializer):
    logo = serializers.SerializerMethodField()
    class Meta:
        model = Customers
        fields = [ 'name', 'logo']
    
    def get_logo(self, obj):
        request = self.context.get('request')
        if obj.logo and hasattr(obj.logo, 'url'):
            return request.build_absolute_uri(obj.logo.url)
        return None

class TeamSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    class Meta:
        model = Team
        fields = ['id', 'name', 'title', 'image']

    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image and hasattr(obj.image, 'url'):
            return request.build_absolute_uri(obj.image.url)
        return None

class ExpertiseSerializer(serializers.ModelSerializer):
    image_l = serializers.SerializerMethodField()
    image_p1 = serializers.SerializerMethodField()
    image_p2 = serializers.SerializerMethodField()

    class Meta:
        model = Expertise
        fields = "__all__"

    def get_image_l(self, obj):
        request = self.context.get("request")
        if obj.image_l and hasattr(obj.image_l, "url"):
            return request.build_absolute_uri(obj.image_l.url)
        return None

    def get_image_p1(self, obj):
        request = self.context.get("request")
        if obj.image_p1 and hasattr(obj.image_p1, "url"):
            return request.build_absolute_uri(obj.image_p1.url)
        return None

    def get_image_p2(self, obj):
        request = self.context.get("request")
        if obj.image_p2 and hasattr(obj.image_p2, "url"):
            return request.build_absolute_uri(obj.image_p2.url)
        return None
    
class ContactSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = '__all__'