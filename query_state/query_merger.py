# query_merger.py

from copy import deepcopy


def merge_query_states(
    prev_state: dict | None,
    current_state: dict
) -> dict:
    """
    Merges previous query_state and current query_state
    based on intent.

    Returns the final merged query_state.
    """

    intent = current_state["intent"]

    # -----------------------------
    # DISCOVER / RESET
    # -----------------------------
    if intent in ("DISCOVER", "RESET"):
        final_state = deepcopy(current_state)
        final_state["query_history"] = []
        final_state["intent"] = intent
        return final_state

    # If no previous state exists, fallback to current
    if not prev_state:
        final_state = deepcopy(current_state)
        final_state["intent"] = intent
        return final_state

    # -----------------------------
    # REFINE
    # -----------------------------
    if intent == "REFINE":
        final_state = deepcopy(prev_state)

        for entity_name, curr_entity in current_state["entities"].items():
            prev_entity = final_state["entities"][entity_name]

            # Activate entity if current is active
            if curr_entity["active"]:
                prev_entity["active"] = True

            # Merge entity-level value
            if curr_entity["value"] is not None:
                prev_entity["value"] = curr_entity["value"]

            # Merge fields
            for field_name, curr_field in curr_entity["fields"].items():
                prev_field = prev_entity["fields"][field_name]

                # Nested field (op/value/qualitative)
                if isinstance(curr_field, dict):
                    for k, v in curr_field.items():
                        if v is not None:
                            prev_field[k] = v
                else:
                    if curr_field is not None:
                        prev_entity["fields"][field_name] = curr_field

        final_state["intent"] = intent
        return final_state

    # -----------------------------
    # RELAX
    # -----------------------------
    if intent == "RELAX":
        final_state = deepcopy(prev_state)

        for entity_name, curr_entity in current_state["entities"].items():
            prev_entity = final_state["entities"][entity_name]

            # If entity is active in current, relax it
            if curr_entity["active"]:
                prev_entity["active"] = False
                prev_entity["value"] = None

            # Remove fields mentioned in current
            for field_name, curr_field in curr_entity["fields"].items():
                if isinstance(curr_field, dict):
                    # If any subfield is non-null, clear entire nested field
                    if any(v is not None for v in curr_field.values()):
                        for k in prev_entity["fields"][field_name]:
                            prev_entity["fields"][field_name][k] = None
                else:
                    if curr_field is not None:
                        prev_entity["fields"][field_name] = None

        final_state["intent"] = intent
        return final_state

    # -----------------------------
    # Fallback (should not happen)
    # -----------------------------
    final_state = deepcopy(current_state)
    final_state["intent"] = intent
    return final_state
