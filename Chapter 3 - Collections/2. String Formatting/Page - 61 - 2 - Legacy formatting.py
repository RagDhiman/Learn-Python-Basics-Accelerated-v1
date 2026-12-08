name = "Rag"
balance = 10.853

summary_a = "Hi {}, you have £{}!".format(name, balance)
summary_b = "Hi %s, you have £%s!" % (name, balance)

print(summary_a)
print(summary_b)