
class ExplorationEngine:

    def __init__(self):
        self.locations = {
            "Reception Hall": {
                "description": "The entrance hall of the abandoned research station.",
                "objects": {
                    "Broken Clock": "The clock stopped at exactly 11:47 PM.",
                    "Wet Footprints": "Footprints lead towards the security room.",
                    "Old Photograph": "A scientist has been scratched out of the photograph."
                }
            },

            "Security Room": {
                "description": "A dark room filled with security monitors.",
                "objects": {
                    "Security Monitor": "The cameras stopped recording at midnight.",
                    "Access Card": "The card belongs to a missing scientist.",
                    "Strange Recording": "A voice whispers: Do not trust anyone."
                }
            },

            "Radio Room": {
                "description": "An isolated room containing an old radio.",
                "objects": {
                    "Old Radio": "A mysterious signal is coming from underground.",
                    "Burnt Note": "The note says: The experiment was never stopped.",
                    "Hidden Key": "A key marked Underground Access."
                }
            }
        }

        self.discovered_clues = []

    def get_locations(self):
        return list(self.locations.keys())

    def explore_location(self, location):
        return self.locations.get(location)

    def inspect_object(self, location, object_name):

        room = self.locations.get(location)

        if not room:
            return "Location not found."

        objects = room["objects"]

        if object_name not in objects:
            return "Object not found."

        clue = objects[object_name]

        if clue not in self.discovered_clues:
            self.discovered_clues.append(clue)

        return clue

    def get_discovered_clues(self):
        return self.discovered_clues
