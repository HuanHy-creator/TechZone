from django import forms

class ContactForm (forms.Form):
    full_name = forms.CharField(max_length=100, label= "Họ và Tên")
    
    email = forms.EmailField(label="Email liên hệ")
    content = forms.CharField(widget= forms.Textarea, label="Nội dung cần hỗ trợ")

    def clean_content(self):
        data = self.cleaned_data['content']
        if "lừa đảo" in data:
            raise forms.ValidationError("Vui lòng không sử dụng từ phù hợp")
        return data
        