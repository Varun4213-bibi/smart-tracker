from django import forms
from .models import Item

class ExpiryDateOCRForm(forms.Form):
    image = forms.ImageField(label="Upload Expiry Date Photo")

class ItemForm(forms.ModelForm):
    class Meta:
        model = Item
        fields = ['name', 'category', 'barcode', 'expiry_date', 'notes']  # Add/remove fields as needed
        widgets = {
            'expiry_date': forms.DateInput(attrs={'type': 'date'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }
