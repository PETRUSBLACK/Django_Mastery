from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response 

from django.http import JsonResponse
from products.models import Product
from products.serializers import ProductSerializer
from django.forms.models import model_to_dict


@api_view()
def api_home(request, *args, **kwargs):
    """
    THIS IS A DRF API VIEW 
    """
    instance = Product.objects.all().order_by("?").first()
    data = {}
    if instance:
        # data['title'] = model_data.title
        # data['content'] = model_data.content
        # data['price'] = model_data.price

        # data = model_to_dict(instance)

        data = ProductSerializer(instance).data
    return Response(data)