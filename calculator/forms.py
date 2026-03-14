from django import forms

class ZakatForm(forms.Form):
    cash = forms.FloatField(
        label="Cash (BDT)",
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Cash in BDT",
            "step": "any",
            "inputmode": "decimal",
        })
    )

    savings = forms.FloatField(
        label="Bank Savings (BDT)",
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Bank savings in BDT",
            "step": "any",
            "inputmode": "decimal",
        })
    )

    investments = forms.FloatField(
        label="Investments / Business (BDT)",
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Investments in BDT",
            "step": "any",
            "inputmode": "decimal",
        })
    )

    debts = forms.FloatField(
        label="Debts / Liabilities (BDT)",
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Debts in BDT",
            "step": "any",
            "inputmode": "decimal",
        })
    )

    gold_vori = forms.FloatField(
        label="Gold (Vori)",
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={
            "placeholder": "Gold vori",
            "step": "any",
            "inputmode": "decimal",
        })
    )

    gold_ana = forms.FloatField(
        label="Gold (Ana)",
        required=False,
        min_value=0,
        max_value=15,
        widget=forms.NumberInput(attrs={
            "placeholder": "Gold ana (0-15)",
            "step": "any",
            "inputmode": "decimal",
        })
    )
