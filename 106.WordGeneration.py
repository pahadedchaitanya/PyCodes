import re

def generate_word(root: str, form: str) -> str:
    if not isinstance(root, str) or not isinstance(form, str):
        raise TypeError("Both root and form must be strings.")
    if not root.isalpha():
        raise ValueError("Root word must contain only alphabetic characters.")

    root = root.lower()
    form = form.lower()

    if form == "plural":
        if root.endswith("y") and root[-2] not in "aeiou":
            return root[:-1] + "ies"
        elif root.endswith(("s", "x", "z", "ch", "sh")):
            return root + "es"
        else:
            return root + "s"

    elif form == "past":
        if root.endswith("e"):
            return root + "d"
        elif re.match(r".*[^aeiou][aeiou][^aeiou]$", root):
            return root + root[-1] + "ed"  # double consonant
        else:
            return root + "ed"

    elif form == "past_participle":
        return generate_word(root, "past")

    elif form == "present_participle":
        if root.endswith("e") and root != "be":
            return root[:-1] + "ing"
        elif re.match(r".*[^aeiou][aeiou][^aeiou]$", root):
            return root + root[-1] + "ing"
        else:
            return root + "ing"

    elif form == "third_person_singular":
        if root.endswith("y") and root[-2] not in "aeiou":
            return root[:-1] + "ies"
        elif root.endswith(("s", "x", "z", "ch", "sh")):
            return root + "es"
        else:
            return root + "s"

    elif form == "comparative":
        if len(root) <= 2:
            return "more " + root
        elif root.endswith("y") and root[-2] not in "aeiou":
            return root[:-1] + "ier"
        elif re.match(r".*[^aeiou][aeiou][^aeiou]$", root):
            return root + root[-1] + "er"
        else:
            return root + "er"

    elif form == "superlative":
        if len(root) <= 2:
            return "most " + root
        elif root.endswith("y") and root[-2] not in "aeiou":
            return root[:-1] + "iest"
        elif re.match(r".*[^aeiou][aeiou][^aeiou]$", root):
            return root + root[-1] + "est"
        else:
            return root + "est"

    else:
        raise ValueError(f"Unsupported form: {form}")



if __name__ == "__main__":
    print(generate_word("play", "plural"))  # plays
    print(generate_word("study", "plural"))  # studies
    print(generate_word("run", "past"))  # ran (irregular not handled here)
    print(generate_word("big", "comparative"))  # bigger
    print(generate_word("happy", "superlative"))  # happiest
    print(generate_word("swim", "present_participle"))  # swimming
