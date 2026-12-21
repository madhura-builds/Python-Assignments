# 7. Predict the output:

# d = {1: "One", 1: "ONE", 2: "Two"}
# print(d)

d = {1: "One", 1: "ONE", 2: "Two"}
print(d)

#output: {1: 'ONE', 2: 'Two'}
#here keys are same so Python considers the latest value of duplicated key and
#replaces the old "one" with "ONE".
#the dictonary will only print the latest value of duplicated keys 
# so the output is:{1: 'ONE', 2: 'Two'}