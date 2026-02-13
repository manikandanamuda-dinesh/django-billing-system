

from django.shortcuts import render
from .models import Product
from .utils import calculate_denominations
from .tasks import send_invoice_email
import math

def billing_view(request):
    if request.method == "POST":
        email = request.POST.get('email')
        product_ids = request.POST.getlist('product_id[]')
        quantities = request.POST.getlist('quantity[]')
        cash_paid = float(request.POST.get('cash_paid', 0))

        bill_items = []
        total_no_tax = 0
        total_tax = 0

        for pid, qty in zip(product_ids, quantities):
            try:
                product = Product.objects.get(product_id=pid)
                qty = int(qty)
                purchase_price = product.price_unit * qty
                tax_val = (purchase_price * product.tax_percentage) / 100
                
                total_no_tax += purchase_price
                total_tax += tax_val
                
                bill_items.append({
                    'id': pid, 'price': product.price_unit, 'qty': qty,
                    'subtotal': purchase_price, 'tax_p': product.tax_percentage,
                    'tax_v': tax_val, 'total': purchase_price + tax_val
                })
            except Product.DoesNotExist:
                continue

        net_price = total_no_tax + total_tax
        rounded_net = math.floor(net_price) # Requirement: Rounded down
        balance = cash_paid - rounded_net
        
        change_breakdown = calculate_denominations(balance)

        # Trigger background email
        send_invoice_email.delay(email, rounded_net)

        context = {
            'items': bill_items, 'total_no_tax': total_no_tax,
            'total_tax': total_tax, 'net_price': net_price,
            'rounded_net': rounded_net, 'balance': balance,
            'change': change_breakdown, 'email': email
        }
        return render(request, 'core/page_2.html', context)

    return render(request, 'core/page_1.html')
