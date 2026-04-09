#retirement.py
import math

def real_return(nominal, inflation):
    return (1 + nominal) / (1 + inflation) - 1


def future_value(amount, inflation, years):
    return amount * ((1 + inflation) ** years)


def present_value_annuity(payment, rate, years):
    if rate == 0:
        return payment * years
    return payment * (1 - (1 + rate) ** -years) / rate


def retirement_corpus(
    current_age=25,
    retirement_age=35,
    phase1_end_age=45,
    life_expectancy=85,
    phase1_monthly=200000,
    phase2_monthly=500000,
    inflation=0.06,
    pre_ret_return=0.11,
    post_ret_return=0.10,
    current_corpus=1000000,
    # sip_mode = "target"
):
    years_to_retirement = retirement_age - current_age

    # Convert to real return
    r_real = real_return(post_ret_return, inflation)

    # Inflate incomes
    phase1_income = future_value(phase1_monthly * 12, inflation, years_to_retirement)
    phase2_income = future_value(phase2_monthly * 12, inflation, phase1_end_age - current_age)

    # Durations
    phase1_years = phase1_end_age - retirement_age
    phase2_years = life_expectancy - phase1_end_age

    # PV at retirement
    pv_phase1 = present_value_annuity(phase1_income, r_real, phase1_years)

    pv_phase2_at_45 = present_value_annuity(phase2_income, r_real, phase2_years)

    # Discount phase 2 back to retirement age
    pv_phase2 = pv_phase2_at_45 / ((1 + r_real) ** phase1_years)

    corpus_at_retirement = pv_phase1 + pv_phase2

    # Discount to present
    corpus_today = corpus_at_retirement / ((1 + pre_ret_return) ** years_to_retirement)
    # SIP 1: Target-based
    sip = required_sip(
        target_corpus=corpus_at_retirement,
        current_corpus=current_corpus,
        rate=pre_ret_return,
        years=years_to_retirement
    )




    projection = generate_projection(current_age,
    retirement_age,
    life_expectancy,
    current_corpus,
    sip,
    pre_ret_return,
    post_ret_return,
    inflation,
    phase1_monthly,
    phase2_monthly,
    phase1_end_age)
    required_line = required_corpus_line(current_age, retirement_age, inflation, corpus_today)

    return {
        "corpus_at_retirement": corpus_at_retirement,
        "corpus_today": corpus_today,
        "sip": sip,
        "projection": projection,
        "required_line": required_line
    }
    # return {
    #     "corpus_at_retirement": corpus_at_retirement,
    #     "corpus_today": corpus_today
    # }
def required_sip(target_corpus, current_corpus, rate, years):
    r = rate/12
    n = years*12
    if r == 0:
        return max((target_corpus - current_corpus) / n, 0)
    future_value_existing = current_corpus * ((1 + r) ** n)
    gap = target_corpus - future_value_existing

    if gap <= 0:
        return 0

    sip_factor = ((1 + r) ** n - 1) / r

    sip = (target_corpus - future_value_existing) / sip_factor

    return max(sip, 0)

def generate_projection(
    current_age,
    retirement_age,
    life_expectancy,
    current_corpus,
    sip,
    pre_ret_return,
    post_ret_return,
    inflation,
    phase1_monthly,
    phase2_monthly,
    phase1_end_age
):
    data = []

    corpus = current_corpus

    for age in range(current_age, life_expectancy + 1):

        # ✅ FIRST append current value (before growth)
        data.append({
            "age": age,
            "portfolio": corpus
        })

        # THEN apply growth
        if age < retirement_age:
            corpus = corpus * (1 + pre_ret_return) + (sip * 12)
        else:
            withdrawal = (
                phase1_monthly * 12 if age < phase1_end_age
                else phase2_monthly * 12
            )
            corpus = corpus * (1 + post_ret_return) - withdrawal

    return data

def required_corpus_line(current_age, retirement_age, inflation, base_requirement):
    data = []

    for age in range(current_age, retirement_age + 1):
        years = age - current_age
        value = base_requirement * ((1 + inflation) ** years)

        data.append({
            "age": age,
            "required": value
        })

    return data