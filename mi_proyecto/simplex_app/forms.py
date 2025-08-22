from django import forms


class SimplexForm(forms.Form):
    coef_obj_x1 = forms.FloatField(label="Coeficiente de x1 en Z", initial=3)
    coef_obj_x2 = forms.FloatField(label="Coeficiente de x2 en Z", initial=5)

    restr1_x1 = forms.FloatField(label="Coeficiente x1 en restricción 1", initial=2)
    restr1_x2 = forms.FloatField(label="Coeficiente x2 en restricción 1", initial=3)
    restr1_rhs = forms.FloatField(label="≤ (lado derecho) restricción 1", initial=12)

    restr2_x1 = forms.FloatField(label="Coeficiente x1 en restricción 2", initial=1)
    restr2_x2 = forms.FloatField(label="Coeficiente x2 en restricción 2", initial=1)
    restr2_rhs = forms.FloatField(label="≤ (lado derecho) restricción 2", initial=5)
