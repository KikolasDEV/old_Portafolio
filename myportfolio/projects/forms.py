from django import forms

class ContactForm(forms.Form):
    nombre = forms.CharField(max_length=150)
    email = forms.EmailField()
    asunto = forms.CharField(max_length=200)
    mensaje = forms.CharField(max_length=5000, widget=forms.Textarea())

    def full_clean(self):
        super().full_clean()
        for field in self:
            if field.errors:
                field.field.widget.attrs["aria-describedby"] = f"{field.auto_id}_error"

    def clean_asunto(self):
        subject = self.cleaned_data["asunto"]
        if "\r" in subject or "\n" in subject:
            raise forms.ValidationError(
                "Use a single line for the subject." if self.lang == "en"
                else "Escribe el asunto en una sola línea."
            )
        return subject

    def __init__(self, *args, lang="es", **kwargs):
        super().__init__(*args, **kwargs)
        self.lang = lang

        if lang == "en":
            labels = {
                "nombre": ("Name", "Enter your name"),
                "email": ("Email", "Enter your email address"),
                "asunto": ("Subject", "Questions, ideas..."),
                "mensaje": ("Message", "Write your message"),
            }
        else:
            labels = {
                "nombre": ("Nombre", "Ingresa tu nombre"),
                "email": ("Correo Electrónico", "Ingresa tu correo electrónico"),
                "asunto": ("Asunto", "Dudas, sugerencias..."),
                "mensaje": ("Mensaje", "Escribe tu mensaje"),
            }

        for field_name, field in self.fields.items():
            label, placeholder = labels[field_name]
            field.label = label
            field.widget.attrs["placeholder"] = placeholder

        self.fields["nombre"].widget.attrs["autocomplete"] = "name"
        self.fields["email"].widget.attrs["autocomplete"] = "email"
        self.fields["mensaje"].widget.attrs["rows"] = 5
