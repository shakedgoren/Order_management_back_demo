import logging
import random
import requests as python_requests
import jwt
from datetime import datetime, timedelta
from django.conf import settings
from django.core.cache import cache
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Customer
from .serializers import CustomerSerializer

logger = logging.getLogger(__name__)

JWT_SECRET = getattr(settings, 'SECRET_KEY', 'fallback-secret-key-for-jwt')

# GreenAPI Credentials
GREEN_API_ID = 'YOUR_GREEN_API_ID_INSTANCE'
GREEN_API_TOKEN = 'YOUR_GREEN_API_TOKEN_INSTANCE'

def generate_customer_token(customer):
    payload = {
        'customer_id': customer.id,
        'exp': datetime.utcnow() + timedelta(days=30),
        'iat': datetime.utcnow()
    }
    return jwt.encode(payload, JWT_SECRET, algorithm='HS256')

def format_whatsapp_number(phone):
    """Format Israeli local numbers to WhatsApp format"""
    phone = ''.join(filter(str.isdigit, phone))
    if phone.startswith('0'):
        phone = '972' + phone[1:]
    return f"{phone}@c.us"

@api_view(['POST'])
def request_otp(request):
    """
    Generate an OTP and send it via WhatsApp using GreenAPI.
    """
    phone = request.data.get('phone')
    if not phone:
        return Response({'error': 'מספר טלפון חסר'}, status=status.HTTP_400_BAD_REQUEST)
    
    # Generate 4-digit OTP
    otp_code = str(random.randint(1000, 9999))
    
    # Store in cache for 5 minutes
    cache.set(f"otp_{phone}", otp_code, timeout=300)
    
    # Send via GreenAPI
    url = f"https://7103.api.greenapi.com/waInstance{GREEN_API_ID}/sendMessage/{GREEN_API_TOKEN}"
    chat_id = format_whatsapp_number(phone)
    message = f"היי! 👋\nקוד האימות שלך להתחברות ל*ג׳חנון על גלגלים* הוא:\n\n*{otp_code}*\n\nבתאבון! 🥐"
    
    try:
        payload = {"chatId": chat_id, "message": message}
        response = python_requests.post(url, json=payload)
        response.raise_for_status()
        return Response({'success': True, 'message': 'OTP sent'})
    except Exception as e:
        logger.error(f"Failed to send OTP via GreenAPI: {e}")
        return Response({'error': 'שגיאה בשליחת הודעת הווטסאפ'}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['POST'])
def verify_otp(request):
    """
    Verify the OTP and return a JWT token.
    """
    phone = request.data.get('phone')
    otp = request.data.get('otp')
    
    if not phone or not otp:
        return Response({'error': 'טלפון או קוד חסרים'}, status=status.HTTP_400_BAD_REQUEST)
        
    cached_otp = cache.get(f"otp_{phone}")
    
    if not cached_otp or cached_otp != str(otp):
        return Response({'error': 'קוד שגוי או שפג תוקפו'}, status=status.HTTP_400_BAD_REQUEST)
        
    # Valid OTP, find or create user
    # Try looking up by just the digits to be safe
    clean_phone = ''.join(filter(str.isdigit, phone))
    
    # Find exact match or match ignoring hyphens
    customer = Customer.objects.filter(phone=phone).first()
    if not customer:
        customer = Customer.objects.filter(phone=clean_phone).first()
        
    if not customer:
        customer = Customer.objects.create(
            phone=phone,
            name="לקוח/ה חדש/ה"
        )
        
    # Clear OTP from cache
    cache.delete(f"otp_{phone}")
        
    token = generate_customer_token(customer)
    serializer = CustomerSerializer(customer)
    
    return Response({
        'token': token,
        'customer': serializer.data
    })
