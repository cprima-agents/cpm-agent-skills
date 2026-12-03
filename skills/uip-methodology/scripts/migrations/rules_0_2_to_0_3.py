"""rules 0.2 -> 0.3: a rule set becomes a decision table; what a rule concludes is `then`.

    actions:              ->  conclusions:           the codes a rule can conclude, with their business words
      FZA: {...}                FZA: {...}
    rulesets:                 rulesets:
      - rules:                  - rules:
          - actions: [FZA]  ->      - then: [FZA]

The word "actions" is taken by the user interface of the systems a robot works in. In a decision table a rule has
conditions (`when`) and a conclusion (`then`), so the codes are the conclusions. The codes themselves are data and stay.

0.3 also knows three optional keys that a migration cannot fill in, because only a person can decide them:
`hit_policy` of a rule set, `when` of a rule (conditions on facts), and `steps` of a conclusion (the process steps
that carry it out). See assets/templates/rules.template.yml.

See decisions_0_1_to_rules_0_2.py for the two functions of a step.
"""

from __future__ import annotations

import re
from typing import Any

from .decisions_0_1_to_rules_0_2 import rename_key

KIND_AFTER, VERSION_AFTER = "rules", "0.3"
NOTE = "rules 0.2 -> 0.3: `actions` -> `conclusions` (top level), `actions` of a rule -> `then`"


def migrate(data: Any) -> None:
    rename_key(data, "actions", "conclusions")
    for ruleset in data.get("rulesets") or []:
        for rule in ruleset.get("rules") or []:
            rename_key(rule, "actions", "then")
    data["version"] = VERSION_AFTER


def rewrite(text: str) -> str:
    text = re.sub(r"^actions:", "conclusions:", text, flags=re.MULTILINE)  # the top-level key
    # In 0.2 `actions` exists only at the top level and in a rule, so every indented `actions:` is the key of a rule.
    text = re.sub(r"^(\s+(?:- )?)actions:", r"\1then:", text, flags=re.MULTILINE)
    return re.sub(r'^version:\s*"?0\.2"?', f'version: "{VERSION_AFTER}"', text, count=1, flags=re.MULTILINE)
