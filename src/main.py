from .citations import build_prompt, validate_answer

def sample_answer():
    return "Employees get 12 casual leaves per year [leave_policy.pdf, p.4]."

def main():
    chunks = [{"source":"leave_policy.pdf","page":4,
               "text":"Employees receive 12 casual leaves per year."}]
    print(build_prompt("How many casual leaves are available?", chunks))
    result = validate_answer(sample_answer(), chunks)
    print("\nValidated result:")
    print(result)

if __name__ == "__main__":
    main()
