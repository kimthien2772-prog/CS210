# File: est_tax.py

def est_tax(income, exemptions):
    """Computes and prints an estimate for federal income tax.
    It assumes a simple standard deduction of $12500
    and a flat tax rate of 20%.

    Args:
    income: income for which the tax is being computed
    exemptions: number of exemptions claimed by the taxpayer

    Returns:
    The due tax for the given income and number of exemptions.
    >>> est_tax(43000, 1)
    3580.0
    """

# Constants for the standard exemption and deduction (USD)
STD_DEDUCT = 12550
STD_EXEMPT = 12550

# Constant for the flat tax rate of 20%
TAX_RATE = .20

# Calculate federal tax by adjusting reported income and
# applying the tax rate
def estimated_tax(income):
    


taxable_income = income - STD_DEDUCT
exempt_adjust = STD_EXEMPT * exemptions
taxable_income = taxable_income - exempt_adjust
estimated_tax = taxable_income * TAX_RATE

print('Estimated tax is:', estimated_tax)

return (estimated_tax)

print(est_tax(43000, 1))