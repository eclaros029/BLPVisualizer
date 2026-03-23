class BLPModel:
    LEVELS = ['U', 'C', 'S', 'TS']

    def __init__(self):
        self.subjects = {}
        self.objects = {}

    def is_valid_level(self, level):
        return level in self.LEVELS

    def add_subject(self, name, start_level, max_level):
        if not self.is_valid_level(start_level) or not self.is_valid_level(max_level):
            return False, "Error: Invalid security level"

        if self.LEVELS.index(start_level) > self.LEVELS.index(max_level):
            return False, "Error: Starting level cannot be higher than max clearance"

        self.subjects[name] = {
            'current_level': start_level,
            'max_level': max_level
        }
        return True, f"Subject {name} added"

    def add_object(self, name, level):
        if not self.is_valid_level(level):
            return False, "Error: Invalid object security level"

        self.objects[name] = {'level': level}
        return True, f"Object {name} added at level {level}"

    def validate_levels(self, subject_name, object_name):
        if subject_name not in self.subjects or object_name not in self.objects:
            return False
        return self.subjects[subject_name]['current_level'] == self.objects[object_name]['level']

    def set_level(self, subject_name, new_level):
        if subject_name not in self.subjects:
            return False, "Subject not found"

        if not self.is_valid_level(new_level):
            return False, "Invalid security level"

        subject = self.subjects[subject_name]
        new_idx = self.LEVELS.index(new_level)
        curr_idx = self.LEVELS.index(subject['current_level'])
        max_idx = self.LEVELS.index(subject['max_level'])

        if new_idx < curr_idx:
            return False, (
                f"DENIED: {subject_name} cannot lower level from "
                f"{subject['current_level']} to {new_level}"
            )

        if new_idx > max_idx:
            return False, (
                f"DENIED: {subject_name} cannot raise level to {new_level} "
                f"(exceeds max {subject['max_level']})"
            )

        old_level = subject['current_level']
        subject['current_level'] = new_level

        if old_level == new_level:
            return True, f"INFO: {subject_name} is already operating at level {new_level}"

        return True, f"INFO: Raised {subject_name}'s current level from {old_level} to {new_level}"

    def read(self, subject_name, object_name):
        if subject_name not in self.subjects or object_name not in self.objects:
            return False, "Subject or Object not found", None

        subject = self.subjects[subject_name]
        obj = self.objects[object_name]

        subj_curr_idx = self.LEVELS.index(subject['current_level'])
        subj_max_idx = self.LEVELS.index(subject['max_level'])
        obj_idx = self.LEVELS.index(obj['level'])

        if obj_idx <= subj_curr_idx:
            return True, (
                f"ALLOW: Obj Lvl ({obj['level']}) <= Subj Curr ({subject['current_level']})."
            ), None

        elif obj_idx <= subj_max_idx:
            subject['current_level'] = obj['level']
            return True, (
                f"ALLOW: Obj Lvl ({obj['level']}) <= Subj Max ({subject['max_level']})."
            ), f"INFO: Raising {subject_name}'s current level to {obj['level']}."

        else:
            return False, (
                f"DENIED: Obj Lvl ({obj['level']}) > Subj Max ({subject['max_level']})."
            ), None

    def write(self, subject_name, object_name):
        if subject_name not in self.subjects or object_name not in self.objects:
            return False, "Subject or Object not found"

        subject = self.subjects[subject_name]
        obj = self.objects[object_name]

        subj_idx = self.LEVELS.index(subject['current_level'])
        obj_idx = self.LEVELS.index(obj['level'])

        if subj_idx <= obj_idx:
            return True, (
                f"ALLOW: Subj Curr ({subject['current_level']}) <= Obj Lvl ({obj['level']})."
            )
        else:
            return False, (
                f"DENIED: Subj Curr ({subject['current_level']}) > "
                f"Obj Lvl ({obj['level']}). No Write Down!"
            )

    def get_state(self):
        return {
            'subjects': {name: data.copy() for name, data in self.subjects.items()},
            'objects': {name: data.copy() for name, data in self.objects.items()}
        }