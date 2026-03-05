# ============================================
# SRI LANKAN TAX CALCULATOR PROJECT
# Session 04: Functions, Lambdas & Functional Programming
# ============================================
# Name: ________________Rangi Nawoda_____________
# Date: _________________2026/02/24____________

# ============================================
# SRI LANKA TAX BRACKETS (Effective April 1, 2025)
# ============================================
# Annual Income (LKR):
#   Up to 1,800,000: 0% (Tax-free!)
#   1,800,001 - 2,800,000: 6%
#   2,800,001 - 3,300,000: 18%
#   3,300,001 - 3,800,000: 24%
#   3,800,001 - 4,300,000: 30%
#   Greater than 4,300,000: 36%
# ============================================


def calculate_income_tax(annual_income):
    """
    Calculate progressive income tax based on Sri Lankan tax brackets
    (effective April 1, 2025).

    Args:
        annual_income: Annual income in LKR (float or int)

    Returns:
        Total income tax amount (float)

    Example:
        >>> calculate_income_tax(4000000)
        330000.0
    """
    tax = 0
    if annual_income > 1800000:
        tax +=(min(annual_income,2800000)- 1800000)* 0.06

    if annual_income > 2800000:
        tax += (min(annual_income,3300000)-2800000)*0.18

    if annual_income >3300000:
        tax += (min(annual_income, 3800000)- 3300000) *0.24

    if annual_income > 380000:
        tax +=(min(annual_income,4300000)-3800000) *0.30

    if annual_income > 4300000:
        tax += (annual_income- 4300000) *0.36

        
    return tax

        
        

            
    # YOUR CODE HERE
    # Implement the progressive tax calculation
    pass


def calculate_effective_tax_rate(annual_income):
    """
    Calculate effective tax rate as a percentage.

    Args:
        annual_income: Annual income in LKR (float or int)

    Returns:
        Effective tax rate as percentage (float)

    Example:
        >>> calculate_effective_tax_rate(4000000)
        8.25
    """
    if annual_income == 0:
        return 0.0
    return (calculate_income_tax(annual_income)/annual_income)*100
    # YOUR CODE HERE
    pass


def calculate_take_home(annual_income):
    """
    Calculate take-home income after tax.

    Args:
        annual_income: Annual income in LKR (float or int)

    Returns:
        Take-home income (float)

    Example:
        >>> calculate_take_home(4000000)
        3670000.0
    """
    return annual_income - calculate_income_tax(annual_income)
    # YOUR CODE HERE
    pass


# ============================================
# HELPER FUNCTIONS FOR DISPLAY (PROVIDED)
# ============================================

def print_taxpayer_details(income):
    """Print detailed tax information for a single taxpayer"""
    tax = calculate_income_tax(income)
    effective_rate = calculate_effective_tax_rate(income)
    take_home = calculate_take_home(income)
    monthly_take_home = take_home / 12

    print(f"\nAnnual Income: Rs. {income:,.2f}")
    print(f"  Income Tax: Rs. {tax:,.2f} ({effective_rate:.2f}%)")
    print(f"  Take-Home (Annual): Rs. {take_home:,.2f}")
    print(f"  Take-Home (Monthly): Rs. {monthly_take_home:,.2f}")
    print("-" * 60)


def print_ranking(sorted_income_tax_pairs):
    """Print ranked list of taxpayers by tax paid"""
    for rank, (income, tax) in enumerate(sorted_income_tax_pairs, start=1):
        print(f"{rank}. Rs. {income:,.2f} - Tax Paid: Rs. {tax:,.2f}")


def print_high_earners(high_earner_incomes):
    """Print details for high earners (>= Rs. 4,300,000)"""
    for income in high_earner_incomes:
        tax = calculate_income_tax(income)
        print(f"Income: Rs. {income:,.2f} - Tax: Rs. {tax:,.2f}")


# ============================================
# MAIN PROGRAM
# ============================================

def main():
    """Main program to demonstrate tax calculations"""

    # Test data: Multiple taxpayer incomes (in LKR)
    incomes = [2500000, 4000000, 5000000, 1500000, 3500000]

    print("=" * 60)
    print("SRI LANKAN TAX CALCULATOR (April 2025 Tax Reforms)")
    print("=" * 60)

    # ========================================
    # TODO 1: Calculate taxes for all incomes using map()
    # ========================================
    # Use map() to calculate income tax for each income
    

    taxes = list(map(calculate_income_tax,incomes)) # YOUR CODE HERE - replace with map()


    # ========================================
    # TODO 2: Filter high earners using filter()
    # ========================================
    # Find all incomes >= Rs. 4,300,000 (highest tax bracket)

    high_earners = list(filter(lambda income: income >= 4300000,incomes))  # YOUR CODE HERE - replace with filter()


    # ========================================
    # TODO 3: Create (income, tax) pairs and sort
    # ========================================
    # 1. Use zip() to pair incomes with taxes
    # 2. Use sorted() to rank by tax amount (highest first)

    sorted_incomes_taxes = sorted(zip(incomes,taxes),key= lambda pair:pair[1],reverse=True)  # YOUR CODE HERE - replace with zip() and sorted()


    # ========================================
    # Display Results (Provided - No need to modify)
    # ========================================

    # Display detailed tax reports
    print("\n" + "=" * 60)
    print("DETAILED TAX REPORTS")
    print("=" * 60)
    for income in incomes:
        print_taxpayer_details(income)

    # Display top taxpayers ranking
    print("\n" + "=" * 60)
    print("TOP TAXPAYERS (Ranked by Tax Paid)")
    print("=" * 60)
    print_ranking(sorted_incomes_taxes)

    # Display high earners
    print("\n" + "=" * 60)
    print("HIGH EARNERS (>= Rs. 4,300,000 - Top Tax Bracket)")
    print("=" * 60)
    print_high_earners(high_earners)

    # ========================================
    # BONUS: Calculate summary statistics
    # ========================================
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)

    total_tax_revenue = sum(taxes)
    average_effective_rate= sum(calculate_effective_tax_rate(i)for i in incomes)/ len(incomes)
    highest_tax = max(taxes)
    lowest_tax = min(taxes)
    average_monthly_take_home= sum(calculate_take_home(i)for i in incomes)/len(incomes)/12

    print(f"total tax revenue:  Rs.{total_tax_revenue:,.2f}")
    print(f"Average effective Tax Rate:{average_effective_rate:.2f}%")
    print(f"Highest Tax Amount:    Rs.{highest_tax:,.2f}")
    print(f"lowest Tax Amount:     Rs. {lowest_tax:,.2f}")
    print(f"average Monthly take-home:    Rs.{average_monthly_take_home:,.2f}")
    
    

    # YOUR CODE HERE (BONUS)
    # Calculate and print:
    # - Total tax revenue: sum(taxes)
    # - Average effective tax rate
    # - Highest and lowest tax amounts: max(taxes), min(taxes)
    # - Average monthly take-home


# Run the program
if __name__ == "__main__":
    main()
