import numpy as np
import time
from multiprocessing import Pool, cpu_count

# -----------------------------
# USER INPUT
# -----------------------------
salary = float(input("Enter Salary: "))
loan_amount = float(input("Enter Loan Amount: "))
age = int(input("Enter Age: "))
simulations = int(input("Enter number of simulations (e.g., 100000): "))

# -----------------------------
# RISK FUNCTION
# -----------------------------
def calculate_probability(_):
    # Random variations (simulate real-world uncertainty)
    income_factor = np.random.normal(salary, salary * 0.1)
    loan_factor = np.random.normal(loan_amount, loan_amount * 0.1)
    age_factor = np.random.normal(age, 5)

    score = (income_factor / loan_factor) * 100

    if age_factor < 25:
        score -= 10
    elif age_factor > 50:
        score -= 5

    return 1 if score > 30 else 0  # 1 = approved

# -----------------------------
# SEQUENTIAL
# -----------------------------
start = time.time()
results_seq = [calculate_probability(i) for i in range(simulations)]
prob_seq = sum(results_seq) / simulations * 100
seq_time = time.time() - start

# -----------------------------
# PARALLEL
# -----------------------------
cores = cpu_count()
start = time.time()

with Pool(cores) as p:
    results_par = p.map(calculate_probability, range(simulations))

prob_par = sum(results_par) / simulations * 100
par_time = time.time() - start

# -----------------------------
# OUTPUT
# -----------------------------
print("\n===== LOAN APPROVAL RESULT =====")
print(f"Approval Probability: {prob_par:.2f}%")

print("\n===== PERFORMANCE =====")
print(f"Sequential Time: {seq_time:.3f} sec")
print(f"Parallel Time:   {par_time:.3f} sec")
print(f"Speedup: {seq_time/par_time:.2f}x")

if par_time < seq_time:
    print("✅ Parallel is faster")
else:
    print("⚠️ Increase simulations")