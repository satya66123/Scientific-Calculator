from utils.statistics import StatisticsCalculator

data = [10,20,30,40,50,60,70,80,90]

print("Mean")
print(StatisticsCalculator.mean(data))

print()

print("Median")
print(StatisticsCalculator.median(data))

print()

print("Mode")
print(StatisticsCalculator.mode(data))

print()

print("Variance")
print(StatisticsCalculator.variance(data))

print()

print("Standard Deviation")
print(StatisticsCalculator.standard_deviation(data))

print()

print("Maximum")
print(StatisticsCalculator.maximum(data))

print()

print("Minimum")
print(StatisticsCalculator.minimum(data))

print()

print("Range")
print(StatisticsCalculator.data_range(data))

print()

print("Quartiles")
print(StatisticsCalculator.quartiles(data))

print()

print("Interquartile Range")
print(StatisticsCalculator.interquartile_range(data))

print()

print("Coefficient Of Variation")
print(StatisticsCalculator.coefficient_of_variation(data))

print()

print("Total")
print(StatisticsCalculator.total(data))

print()

print("Count")
print(StatisticsCalculator.count(data))