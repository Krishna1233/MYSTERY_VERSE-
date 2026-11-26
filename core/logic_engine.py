
class LogicEngine:

    def analyze_connections(self, evidence, suspects):

        connections = []

        for clue in evidence:

            clue_text = str(clue).lower()

            for suspect in suspects:

                suspect_name = str(suspect).lower()

                if suspect_name in clue_text:

                    connections.append({
                        "suspect": suspect,
                        "evidence": clue,
                        "connection": "Name mentioned in evidence"
                    })

        return {
            "total_connections": len(connections),
            "connections": connections
        }

    def compare_statements(self, statement_one, statement_two):

        if statement_one.strip().lower() == statement_two.strip().lower():
            return {
                "consistent": True,
                "message": "Statements match."
            }

        return {
            "consistent": False,
            "message": "Statements differ and need investigation."
        }
