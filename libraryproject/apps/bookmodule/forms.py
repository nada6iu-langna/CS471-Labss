from django import forms
from apps.bookmodule.models import Book, Student, Address, Student2, Address2, Product

class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'price', 'edition']

        # Lab 11 - Task 1
class AddressChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return obj.city


class StudentForm(forms.ModelForm):
    address = AddressChoiceField(
        queryset=Address.objects.all()
    )

    class Meta:
        model = Student
        fields = ['name', 'age', 'address']

        # Lab 11 - Task 2
class Student2Form(forms.ModelForm):
    addresses = forms.ModelMultipleChoiceField(
        queryset=Address2.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student2
        fields = ['name', 'age', 'addresses']

        # Lab 11 - Task 3: Product Form
class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'price', 'description', 'image']