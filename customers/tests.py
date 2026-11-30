from django.test import SimpleTestCase

from .forms import CustomerForm


class CustomerFormattingTests(SimpleTestCase):
    def test_formats_valid_cpf_and_mobile_phone(self):
        form = CustomerForm(data={"name": "Maria", "document": "52998224725", "phone": "11987654321", "email": "", "address": "", "notes": ""})
        self.assertTrue(form.is_valid(), form.errors)
        self.assertEqual(form.cleaned_data["document"], "529.982.247-25")
        self.assertEqual(form.cleaned_data["phone"], "(11) 98765-4321")

    def test_rejects_invalid_cpf_and_phone(self):
        form = CustomerForm(data={"name": "Maria", "document": "11111111111", "phone": "123", "email": "", "address": "", "notes": ""})
        self.assertFalse(form.is_valid())
        self.assertIn("document", form.errors)
        self.assertIn("phone", form.errors)

    def test_mask_attributes_are_present(self):
        form = CustomerForm()
        self.assertEqual(form.fields["document"].widget.attrs["data-mask"], "cpf")
        self.assertEqual(form.fields["phone"].widget.attrs["data-mask"], "phone")
