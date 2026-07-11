# credits: lab 2 assignment which had a similar prompt as this project

def tax(gross_pay):
    """
    Determines the tax withheld from gross pay.

    Parameters:
        gross_pay (float): The employee's gross pay

    Returns:
        float: The tax withheld
    """
    # implemented the tax function
    return gross_pay * 0.15  # assignment specifies a flat tax rate of 15%

def netpay(hours):
    """
    Determines the employee's net pay based on hours worked.

    Parameters:
        hours (float): Number of hours worked

    Returns:
        float: Net pay rounded to two decimal places
    """
    hourly_rate =  16.25 # defined hourly rate
    gross_pay = hours * hourly_rate # calculate gross pay
    net = gross_pay - tax(gross_pay) # call the auxiliary function tax() to compute tax witholding
    return round (net, 2) # round the net pay to two decimal places as required

# test values print as expected :
    # print(tax(200)) = 30
    # print(netpay(1)) = 13.81

def main():
    """ Net pay program driver. """
    # main function to test netpay using the example values 
    # provided in the assignment instructions
    print('For 1 hour of work, netpay is: ', netpay(1))
    print('For 40 hours of work, netpay is: ', netpay(40))
    return None

if __name__ == '__main__':
    main()