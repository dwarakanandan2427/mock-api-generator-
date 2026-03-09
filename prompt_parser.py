def parse_prompt(prompt):

    prompt = prompt.lower()

    if "user" in prompt:
        return "users"

    if "product" in prompt:
        return "products"

    if "order" in prompt:
        return "orders"

    return "items"