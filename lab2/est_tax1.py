# File: est_tax.py

def est_tax(income, exemptions):
    STD_DEDUCT = 12550
    STD_EXEMPT = 12550
    TAX_RATE = 0.20

    taxable_income = taxable(income, exemptions, STD_EXEMPT, STD_DEDUCT)
    estimated_tax = taxable_income * TAX_RATE

    return taxable_income, estimated_tax


def taxable(income, exemptions, exempt_amount, deduct_amount):
    taxable_income = income - deduct_amount
    taxable_income -= exempt_amount * exemptions
    return taxable_income


taxable_income, estimated_tax = est_tax(43000, 1)
print('Taxable income is:', taxable_income)
print('Estimated tax is:', estimated_tax)
