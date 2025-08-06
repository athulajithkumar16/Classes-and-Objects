from employee import Employee, PermanentEmployee, ContractEmployee

alice = PermanentEmployee("Alice", 101, 50000)
alice.display()

# # Contract employee details
bob = ContractEmployee("Bob", 102, 120, 200)
bob.display()