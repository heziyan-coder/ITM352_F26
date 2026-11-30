
# Exercise 0
# Check if the packages are installed

import importlib.util

packages = ["scipy", "statsmodels", "matplotlib"]

for package in packages:
    if importlib.util.find_spec(package):
        print(package, "is installed")
    else:
        print(package, "is not installed")
