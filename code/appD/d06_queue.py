# Program D.6: Simulating a bank counter (a single-server queue)
# Customers arrive on average every 2 minutes; service takes on average 1.6 minutes.
import numpy as np

rng = np.random.default_rng(6)
def simulate(mean_arrival, mean_service, customers=100_000):
    arrivals = np.cumsum(rng.exponential(mean_arrival, customers))
    service = rng.exponential(mean_service, customers)
    start = np.empty(customers); finish = np.empty(customers)
    free_at = 0.0
    for i in range(customers):
        start[i] = max(arrivals[i], free_at)
        finish[i] = start[i] + service[i]
        free_at = finish[i]
    return np.mean(start - arrivals)

print(" service time   utilisation   mean wait (sim)   mean wait (theory)")
for s in [1.0, 1.4, 1.6, 1.8]:
    rho = s / 2.0
    print(f"{s:12.1f}   {rho:11.2f}   {simulate(2.0, s):15.2f}   {rho * s / (1 - rho):18.2f}")
print("As the counter approaches full use, the waiting time grows without limit.")
