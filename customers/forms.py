from django import forms
from django.core.exceptions import ValidationError
from .models import Customer, Vehicle


def only_digits(value):
    return "".join(character for character in (value or "") if character.isdigit())


def format_cpf(value):
    digits = only_digits(value)
    return f"{digits[:3]}.{digits[3:6]}.{digits[6:9]}-{digits[9:11]}"


def valid_cpf(value):
    digits = only_digits(value)
    if len(digits) != 11 or len(set(digits)) == 1:
        return False
    for position in (9, 10):
        total = sum(int(digits[index]) * (position + 1 - index) for index in range(position))
        check = (total * 10 % 11) % 10
        if check != int(digits[position]):
            return False
    return True


def format_phone(value):
    digits = only_digits(value)
    if len(digits) == 11:
        return f"({digits[:2]}) {digits[2:7]}-{digits[7:]}"
    return f"({digits[:2]}) {digits[2:6]}-{digits[6:]}"


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ("name", "document", "phone", "email", "address", "notes")
        widgets = {
            "document": forms.TextInput(attrs={"data-mask": "cpf", "inputmode": "numeric", "maxlength": "14", "placeholder": "000.000.000-00"}),
            "phone": forms.TextInput(attrs={"data-mask": "phone", "inputmode": "tel", "maxlength": "15", "placeholder": "(00) 00000-0000"}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
        labels = {"document": "CPF"}

    def clean_document(self):
        document = self.cleaned_data.get("document", "")
        if not document:
            return ""
        if not valid_cpf(document):
            raise ValidationError("Informe um CPF válido.")
        return format_cpf(document)

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "")
        digits = only_digits(phone)
        if len(digits) not in (10, 11):
            raise ValidationError("Informe um telefone com DDD e 10 ou 11 dígitos.")
        return format_phone(phone)


class VehicleForm(forms.ModelForm):
    class Meta:
        model = Vehicle
        fields = ("owner", "plate", "brand", "model", "year", "color", "mileage", "chassis", "notes")
        widgets = {"notes": forms.Textarea(attrs={"rows": 3})}
