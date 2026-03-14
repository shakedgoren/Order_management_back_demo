import os
import requests
import logging

logger = logging.getLogger(__name__)

def send_whatsapp_message(phone, message):
    id_instance = os.environ.get('GREEN_API_ID_INSTANCE', 'YOUR_GREEN_API_ID_INSTANCE')
    api_token = os.environ.get('GREEN_API_TOKEN_INSTANCE', 'YOUR_GREEN_API_TOKEN_INSTANCE')
    
    if not id_instance or not api_token or id_instance == 'YOUR_GREEN_API_ID_INSTANCE':
        logger.warning("Green-API credentials not found. WhatsApp message skipped.")
        return False
        
    url = f"https://api.green-api.com/waInstance{id_instance}/sendMessage/{api_token}"
    
    # Format phone number for WhatsApp: change 05X to 9725X
    clean_phone = ''.join(filter(str.isdigit, phone))
    if clean_phone.startswith('0'):
        wa_phone = '972' + clean_phone[1:] + '@c.us'
    elif clean_phone.startswith('972'):
        wa_phone = clean_phone + '@c.us'
    else:
        wa_phone = clean_phone + '@c.us'
        
    payload = {
        "chatId": wa_phone,
        "message": message
    }
    
    try:
        response = requests.post(url, json=payload, timeout=10)
        return response.status_code == 200
    except Exception as e:
        logger.error(f"Failed to send WhatsApp message: {str(e)}")
        return False

def send_order_confirmation(order):
    if not order.customer or not order.customer.phone:
        return False
        
    loc = 'יבנה' if order.location == 'yavne' else 'צומת עיינות'
    is_delivery = order.order_type == 'delivery'
    
    message = (
        f"היי {order.customer.name},\n"
        f"הזמנתך לג'חנון על גלגלים התקבלה! 🎉\n\n"
    )
    
    if is_delivery:
        message += f"🛵 משלוח ל: {order.delivery_address or 'לכתובת שסיפקת'}\n"
        message += f"⏰ שעת משלוח משוערת: {order.delivery_time or 'בהקדם'}\n\n"
    else:
        message += f"📍 איסוף מ: {loc}\n"
        message += f"⏰ שעת איסוף משוערת: {order.delivery_time or 'בהקדם'}\n\n"
        
    message += "🛒 פירוט ההזמנה:\n"
    for item in order.items.all():
        message += f"- {item.quantity}x {item.item_name}\n"
    
    if is_delivery:
        message += f"\n💳 סה\"כ לתשלום: ₪{order.total_price}\n\n"
    else:
        message += f"\n💳 סה\"כ לתשלום במקום: ₪{order.total_price}\n\n"
        
    message += "בתאבון, צוות הג'חנון 🥖"
    
    # Send non-blocking or fire-and-forget
    # In a real setup, Celery should be used, but since we want to avoid complex infrastructure, 
    # we just send it synchronously with a short timeout.
    return send_whatsapp_message(order.customer.phone, message)
