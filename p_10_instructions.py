# functions go here

def statement_generator(statement, decoration):
    print(f"{decoration * 5} {statement} {decoration * 5}")

# Display instructions
def instructions():
    statement_generator(statement: "Instructions", decoration "-")


# Main routine goes here
