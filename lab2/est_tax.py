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
    tax_inc = taxable(income, exemptions, STD_EXEMPT, STD_DEDUCT)
    est_tax = tax_inc * TAX_RATE

    print('Estimated tax is:', est_tax)
    return est_tax

def taxable(income, exemptions, exempt_amount, deduct_amount):
    """Adjust gross income to taxable income by applying the
    standard deduction and exemptions.

    Args:
        income: gross income for which the tax is being computed
        exemptions: the number of personal exemptions
        exempt_amount: the dollar amount for each exemption
        deduct_amount: the dollar amount for the standard deduction
    Returns:
        TODO: Should this function return a value or print
        the result?? 
            I think this function would return a value because it's 
            a helper (auxiliary) function because the value is used 
            by the est_tax function to calculate the taxable income.

            taxable_income = income - deduct_amount
            taxable_income = taxable_income - (exempt_amount * exemptions)
        
    >>> taxable(43000, 1, 12550, 12550)
    17900
    """
    # TODO: Write the function code here, 
    # pay special attention to the return
    
    # constats for the tax exemption and deduction
    deduct_amount = 12550
    exempt_amount = 12550

    # adjust gross income to taxable income
    taxable_income = income - deduct_amount
    exempt_adjust = exempt_amount * exemptions
    taxable_income = taxable_income - exempt_adjust
    
    print('Taxable income is:', taxable_income)
    return taxable_income

est_tax(43000, 1)