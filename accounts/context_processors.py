from urllib.parse import uses_relative
from accounts.models import UserProfile
from vendor.models import Vendor
from django.conf import settings

def get_vendor(request):
    try:
        vendor = Vendor.objects.get(user=request.user)
    except Exception:
        vendor = None
    return dict(vendor=vendor)


def get_user_profile(request):
    try:
        user_profile = UserProfile.objects.get(user=request.user)
    except Exception:
        user_profile = None
    return dict(user_profile=user_profile)



def get_locationiq_token(request):
    return {'LOCATIONIQ_ACCESS_TOKEN': settings.LOCATIONIQ_ACCESS_TOKEN}


def get_stripe_key(request):
    return {'STRIPE_PUBLIC_KEY': settings.STRIPE_PUBLIC_KEY}