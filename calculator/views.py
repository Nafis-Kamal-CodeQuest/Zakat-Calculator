from django.shortcuts import render
from .forms import ZakatForm

def zakat_calculator(request):
    # Initialize variables so they exist on GET too
    zakat = 0
    total = 0
    gold_in_gram = 0
    gold_value = 0
    is_due = False
    result_ready = False
    calculation_error = ""

    # Fixed gold price in BDT per gram (update manually if needed)
    gold_price = 20141.9
    nisab = 87.48 * gold_price  # default nisab using fixed gold price

    data = request.POST if request.method == "POST" else request.GET
    field_keys = ("cash", "savings", "investments", "debts", "gold_vori", "gold_ana")
    has_values = any((data.get(k) or "").strip() != "" for k in field_keys)
    submitted = request.method == "POST" or data.get("submitted") == "1" or has_values

    if submitted:
        form = ZakatForm(data)
        result_ready = True
        if form.is_valid():

            # Assets
            cash = float(form.cleaned_data.get("cash") or 0)
            savings = float(form.cleaned_data.get("savings") or 0)
            investments = float(form.cleaned_data.get("investments") or 0)
            debts = float(form.cleaned_data.get("debts") or 0)

            # Gold inputs
            gold_vori = float(form.cleaned_data.get("gold_vori") or 0)
            gold_ana = float(form.cleaned_data.get("gold_ana") or 0)

            # Convert gold to grams
            gold_in_gram = (gold_vori * 11.66) + (gold_ana * 0.729)

            # Total gold value in BDT
            gold_value = gold_in_gram * gold_price

            # Total wealth
            total = cash + savings + investments + gold_value - debts

            # Nisab in BDT
            nisab = 87.48 * gold_price  # 7.5 vori = 87.48 grams

            # Zakat calculation
            if total >= nisab:
                zakat = total * 0.025
                is_due = True
            else:
                zakat = 0
                is_due = False
        else:
            calculation_error = "Please use numbers only (no commas or text) and keep Ana between 0-15."

    else:
        form = ZakatForm()

    return render(request, "calculator/zakat.html", {
        "form": form,
        "zakat": zakat,
        "total": total,
        "gold_in_gram": gold_in_gram,
        "gold_value": gold_value,
        "nisab": nisab,
        "gold_price": gold_price,
        "is_due": is_due,
        "result_ready": result_ready,
        "calculation_error": calculation_error,
    })
