# Program 8.6: Overfitting - a perfect fit to the data can predict badly
import numpy as np

rng = np.random.default_rng(3)
f = lambda x: np.sin(2 * np.pi * x)
x_train = np.linspace(0, 1, 12)
y_train = f(x_train) + rng.normal(0, 0.2, x_train.size)
x_test = rng.uniform(0, 1, 200)
y_test = f(x_test) + rng.normal(0, 0.2, x_test.size)

print("degree   train RMSE   test RMSE")
for deg in [1, 3, 5, 7, 9, 11]:
    p = np.polynomial.Polynomial.fit(x_train, y_train, deg)
    tr = np.sqrt(np.mean((p(x_train) - y_train)**2))
    te = np.sqrt(np.mean((p(x_test) - y_test)**2))
    print(f"{deg:6d}   {tr:10.4f}   {te:9.4f}")
