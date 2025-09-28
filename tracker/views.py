from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
import datetime
from .models import Item, Product
from .forms import ItemForm
import pytesseract
from PIL import Image
import re
import base64
from io import BytesIO
import cv2
import numpy as np

# Set Tesseract path if needed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_expiry_view(request):
    expiry_date = None
    extracted_text = None
    error_message = None

    if request.method == "POST":
        b64_image = request.POST.get('captured_image')
        if b64_image and b64_image.startswith('data:image'):
            try:
                # Decode and preprocess image for OCR
                b64_image = b64_image.split(',', 1)[1]
                img_data = base64.b64decode(b64_image)
                pil_img = Image.open(BytesIO(img_data))

                # Adaptive threshold preprocessing for blister packs
                img_cv = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
                gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
                processed = cv2.adaptiveThreshold(
                    gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 21, 11
                )
                pil_proc = Image.fromarray(processed)

                # OCR extraction
                extracted_text = pytesseract.image_to_string(pil_proc, config='--psm 6')

                print("=== RAW OCR OUTPUT ===")
                print(repr(extracted_text))

                # Normalize and correct OCR quirks for medicine labels
                cleaned = extracted_text.replace('\n',' ').replace('\r',' ').upper()
                corrected = (cleaned
                    .replace("5EP", "SEP")
                    .replace("0CT", "OCT")
                    .replace("N0V", "NOV")
                    .replace("E3P", "EXP").replace("EXR", "EXP")
                    .replace("EXPIRY", "EXP")
                    .replace("O", "0")  # Use with caution
                    .replace("JAN1", "JAN")
                )
                print("=== CLEANED FOR REGEX ===")
                print(repr(corrected))

                # Patterns for medicine-style expiry
                patterns = [
                    r'\b([A-Z]{3})[\.\s\:\-,]*([12][09][0-9]{2})\b',                  # SEP.2027
                    r'EXP[\s\:\.\-]*([A-Z]{3})[\s\.\:,]*([12][09][0-9]{2})\b',        # EXP SEP 2027
                    r'EXP[\s\:\.\-]*([01][0-9])[\/\.:\-\s]*([12][09][0-9]{2})',       # EXP 09/2027
                    r'([01][0-9])[\/\.:\-\s]*([12][09][0-9]{2})',                     # 09/2027 or 09-2027
                    r'([12][09][0-9]{2})[\/\.:\-\s]*([01][0-9])',                     # 2027/09
                    # Aggressive/fuzzy
                    r'\b([5S][EP][F])[\.\s\:\-\,]*([12][09][0-9]{2})\b',              # Accept OCR errors
                    r'[E3][XK][P8][\s\:\.\-]*([A-Z0-9]{3})[\.\s\:\-\,]*([12][09][0-9]{2})\b', # E3P SEP
                ]
                current_year = datetime.datetime.now().year

                for pattern in patterns:
                    match = re.search(pattern, corrected, re.IGNORECASE)
                    if match and len(match.groups()) >= 2:
                        month, year = match.group(1).upper(), match.group(2)
                        # month can be MM or MON
                        try:
                            year_int = int(year)
                        except ValueError:
                            continue
                        if current_year - 2 <= year_int <= current_year + 10:  # year plausibility
                            if len(month) == 3 and month.isalpha():
                                expiry_date = f"{month} {year}"
                            else:
                                expiry_date = f"{month}/{year}"
                            break
                if not expiry_date:
                    error_message = "Expiry not found or year looks unrealistic. Try again with a close, bright expiry region."
            except Exception as e:
                error_message = f"Error processing image: {e}"
        else:
            error_message = "No image captured."

    return render(request, 'ocr_expiry.html', {
        'expiry_date': expiry_date,
        'extracted_text': extracted_text,
        'error_message': error_message,
    })


def view_items(request):
    items = Item.objects.all().order_by('expiry_date')
    today_date = datetime.date.today()
    for item in items:
        if item.expiry_date:
            item.days_left = (item.expiry_date - today_date).days
            item.abs_days_left = abs(item.days_left)
        else:
            item.days_left = None
            item.abs_days_left = None

        if item.days_left is not None:
            if item.days_left < 0:
                item.expiry_status = 'Expired'
            elif item.days_left == 0:
                item.expiry_status = 'Expires Today'
            elif item.days_left <= 7:
                item.expiry_status = 'Expiring Soon'
            elif item.days_left <= 30:
                item.expiry_status = 'Expiring in 30 Days'
            else:
                item.expiry_status = 'Safe'
        else:
            item.expiry_status = 'Unknown'

    return render(request, 'view_items.html', {'items': items, 'today_date': today_date})

def home(request):
    return render(request, 'home.html')


# Helper to parse expiry string to proper date
def parse_expiry_date_string(date_str):
    for fmt in ("%m/%Y", "%m-%Y", "%Y-%m", "%Y/%m", "%b %Y"):
        try:
            parsed = datetime.datetime.strptime(date_str, fmt)
            return parsed.replace(day=1).date()
        except ValueError:
            continue
    try:
        parsed = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return parsed.date()
    except ValueError:
        pass
    return None

def add_item(request):
    if request.method == 'POST':
        form = ItemForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view_items')
    else:
        barcode = request.GET.get('barcode', '').strip()
        expiry_date_raw = request.GET.get('expiry_date', '').strip()

        initial_data = {'barcode': barcode}
        if expiry_date_raw:
            parsed = parse_expiry_date_string(expiry_date_raw)
            if parsed:
                initial_data['expiry_date'] = parsed.isoformat()
            else:
                initial_data['expiry_date'] = expiry_date_raw  # fallback if can't parse

        form = ItemForm(initial=initial_data)
    today_date = datetime.date.today().isoformat()
    return render(request, 'add_item.html', {'form': form, 'today_date': today_date})

def scan_product(request):
    today_date = datetime.date.today().isoformat()
    return render(request, 'scan.html', {'today_date': today_date})

def product_list(request):
    products_qs = Product.objects.all().values()
    return JsonResponse(list(products_qs), safe=False)

def lookup_product(request):
    barcode = request.GET.get('barcode', '').strip()
    try:
        product = Product.objects.get(barcode=barcode)
        return JsonResponse({
            'exists': True,
            'product_name': product.product_name,
        })
    except Product.DoesNotExist:
        return JsonResponse({
            'exists': False,
            'product_name': None,
        })

def delete_item(request, item_id):
    if request.method == 'POST':
        item = get_object_or_404(Item, id=item_id)
        item.delete()
    return redirect('view_items')
