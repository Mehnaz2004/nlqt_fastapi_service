# query_state.py

from copy import deepcopy

INITIAL_QUERY_STATE = {
    "intent": None,

    "entities": {
        "stream": {
            "active": False,
            "value": None,
            "fields": {
                "stream_name": None
            }
        },

        "course": {
            "active": False,
            "value": None,
            "fields": {
                "course_name": None,
                "course_type_name": None,
                "level": None,
                "duration_years": None,
                "base_eligibility": None
            }
        },

        "specialization": {
            "active": False,
            "value": None,
            "fields": {
                "specialization_name": None
            }
        },

        "exam": {
            "active": False,
            "value": None,
            "fields": {
                "name": None,
                "exam_scope": None,
                "applicable_level": None,
                "state": None
            }
        },

        "college": {
            "active": False,
            "value": None,
            "fields": {
                "college_name": None,
                "typeofuni": None,
                "established_year": {
                    "op": None,
                    "value": None
                },
                "city": None,
                "state": None,
                "approvals": None,
                "rating": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                }
            }
        },

        "placement": {
            "active": False,
            "value": None,
            "fields": {
                "year": None,
                "highest_package": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "lowest_package": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "avg_package": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                }
            }
        },

        "rating": {
            "active": False,
            "value": None,
            "fields": {
                "year": None,
                "hostel": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "academic": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "faculty": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "infra": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                },
                "placement": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                }
            }
        },

        "cutoff": {
            "active": False,
            "value": None,
            "fields": {
                "category": None,
                "year": None,
                "cutoff_type": None,
                "cutoff_value": {
                    "op": None,
                    "value": None,
                    "qualitative": None
                }
            }
        }
    },

    "query_history": []
}


class QueryState:
    def __init__(self):
        self.state = deepcopy(INITIAL_QUERY_STATE)
        self.prev_state = None  # Snapshot of state before current turn

    # ---------- Snapshot helpers ----------
    def snapshot(self):
        """Store current state before applying Gemini output."""
        self.prev_state = deepcopy(self.state)

    # ---------- Read helpers ----------
    def get_last_query(self):
        if not self.state["query_history"]:
            return None
        return self.state["query_history"][-1]

    def get_prompt_context(self):
        return {
            "previous_query": self.get_last_query(),
            "query_state": self.state
        }

    def to_dict(self):
        return self.state

    # ---------- Mutation helpers ----------
    def apply_gemini_output(self, gemini_output: dict):
        """
        For now:
        - Replace intent
        - Replace entities
        Later:
        - Intent-based merging will live here
        """
        self.state["intent"] = gemini_output.get("intent")
        self.state["entities"] = gemini_output.get("entities")

    def commit_turn(self, user_query: str):
        self.state["query_history"].append(user_query)
