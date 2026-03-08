# main.py

import json
from query_state.query_state import QueryState
from llm.gemini_client import run_prompt_1, run_prompt_2
from query_state.query_merger import merge_query_states


def main():
    print("NLQT v2 — Conversational Mode")
    print("Type your query. Type 'exit' to quit.\n")

    # One query state per session
    query_state = QueryState()

    while True:
        try:
            user_query = input(">> ").strip()

            if not user_query:
                continue

            if user_query.lower() == "exit":
                print("Exiting NLQT. Bye 👋")
                break

            # 1️⃣ Snapshot state BEFORE Gemini call
            query_state.snapshot()
            prev_query_state = query_state.prev_state

            # 2️⃣ Prepare context for Gemini
            context = query_state.get_prompt_context()

            # 3️⃣ Run Prompt-1 (single-turn extraction)
            current_query_state = run_prompt_1(
                current_query=user_query,
                previous_query=context["previous_query"],
                query_state=context["query_state"]
            )

            # 4️⃣ Merge states based on intent
            final_query_state = merge_query_states(
                prev_state=prev_query_state,
                current_state=current_query_state
            )

            # 5️⃣ Update canonical state
            query_state.state = final_query_state

            # 6️⃣ Update query history ONLY when required
            if current_query_state["intent"] in ("DISCOVER", "RESET"):
                query_state.state["query_history"] = [user_query]

            elif current_query_state["intent"] == "REFINE":
                query_state.commit_turn(user_query)

            # RELAX → do NOT update query history

            # 7️⃣ Generate SQL from final query state
            final_query_state_dict = query_state.to_dict()
            sql = run_prompt_2(final_query_state_dict)

            # 8️⃣ Print visibility
            print("\n--- PREVIOUS QUERY STATE ---")
            print(json.dumps(prev_query_state, indent=2))

            print("\n--- CURRENT QUERY STATE (Gemini Output) ---")
            print(json.dumps(current_query_state, indent=2))

            print("\n--- FINAL MERGED QUERY STATE ---")
            print(json.dumps(final_query_state_dict, indent=2))

            print("\n--- GENERATED SQL (Gemini-2) ---")
            print(sql)
            print()

        except KeyboardInterrupt:
            print("\nInterrupted. Exiting NLQT. Bye 👋")
            break

        except Exception as e:
            print(f"[ERROR] {e}")


if __name__ == "__main__":
    main()
