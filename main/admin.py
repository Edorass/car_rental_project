from django.contrib import admin
from .models import Car


class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'description')  
    search_fields = ('name', 'description')         
    list_filter = ('price',)                       
    ordering = ('name',)                            
    
    readonly_fields = ('image_tag',)

    def image_tag(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="width: 100px; height:auto;" />')
        return "-"
    image_tag.short_description = 'Image Preview'


admin.site.register(Car, CarAdmin)
