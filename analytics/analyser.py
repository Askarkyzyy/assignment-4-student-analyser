class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        raise NotImplementedError()


class GpaAnalyser(DataAnalyser):
    def analyse(self):
        gpas = []
        high = 0

        for s in self.students:
            try:
                gpa = float(s["GPA"])
                gpas.append(gpa)

                if gpa > 3.5:
                    high += 1
            except:
                continue

        self.result = {
            "analysis": "GPA Statistics",
            "total_students": len(gpas),
            "average_gpa": round(sum(gpas) / len(gpas), 2) if gpas else 0,
            "max_gpa": max(gpas) if gpas else 0,
            "min_gpa": min(gpas) if gpas else 0,
            "high_performers": high
        }

        return self.result

    def print_results(self):
        print("\n==============================")
        print("GPA ANALYSIS REPORT")
        print("==============================")

        for k, v in self.result.items():
            print(f"{k}: {v}")

        print("==============================\n")