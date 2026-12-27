import json

# updating function
def apply_rules(target, rules):
    for key, rule_value in rules.items():
        if key not in target:
            continue

        if isinstance(rule_value, dict) and isinstance(target[key], dict):
            apply_rules(target[key], rule_value)
        elif isinstance(rule_value, str):
            target[key] = eval(rule_value, {"__builtins__": {}}, {"parent": target[key]})
        else:
            target[key] = rule_value

def make_variant(source_file, rule_file, destination_file):
    # open files
    with open(
        source_file, "r", encoding="utf-8"
    ) as source, open(
      rule_file, encoding="utf-8"
    ) as rule, open(
        destination_file, "w", encoding="utf-8"
    ) as destination:
        # load files into variables
        content = json.load(source)
        rules = json.load(rule)

        # apply update function
        apply_rules(content, rules)

        # dump into new file
        json.dump(content, destination, indent=2, ensure_ascii=False)
