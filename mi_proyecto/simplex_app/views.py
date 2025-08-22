import pulp
from django.shortcuts import render

from .forms import SimplexForm

# Create your views here.


def simplex_solver(request):
    result = None
    if request.method == "POST":
        form = SimplexForm(request.POST)
        if form.is_valid():
            # Extraer datos del form
            c1 = form.cleaned_data['coef_obj_x1']
            c2 = form.cleaned_data['coef_obj_x2']

            r1x1 = form.cleaned_data['restr1_x1']
            r1x2 = form.cleaned_data['restr1_x2']
            r1rhs = form.cleaned_data['restr1_rhs']

            r2x1 = form.cleaned_data['restr2_x1']
            r2x2 = form.cleaned_data['restr2_x2']
            r2rhs = form.cleaned_data['restr2_rhs']

            # Definir problema
            prob = pulp.LpProblem("SimplexDemo", pulp.LpMaximize)

            x1 = pulp.LpVariable("x1", lowBound=0)
            x2 = pulp.LpVariable("x2", lowBound=0)

            # Función objetivo
            prob += c1*x1 + c2*x2

            # Restricciones
            prob += r1x1*x1 + r1x2*x2 <= r1rhs
            prob += r2x1*x1 + r2x2*x2 <= r2rhs

            # Resolver
            prob.solve()

            result = {
                "estado": pulp.LpStatus[prob.status],
                "x1": x1.value(),
                "x2": x2.value(),
                "Z": pulp.value(prob.objective)
            }
    else:
        form = SimplexForm()

    return render(request, "simplex_app/home.html", {"form": form, "result": result})
