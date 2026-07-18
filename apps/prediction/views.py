from django.shortcuts import render

from .forms import WellInputForm
from .services import PredictionService


def predict_view(request):
    """
    Thin view: validates the form, delegates to the service layer, renders
    a template. No business logic here (see architecture.md "Layering Rule").
    """
    if request.method == "POST":
        form = WellInputForm(request.POST)
        if form.is_valid():
            record = PredictionService.predict_and_save(form.cleaned_data)
            return render(request, "prediction/result.html", {"record": record})
    else:
        form = WellInputForm()

    return render(request, "prediction/form.html", {"form": form})