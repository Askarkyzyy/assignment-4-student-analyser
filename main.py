from analytics import FileManager, DataLoader, GpaAnalyser, ResultSaver, Report

if __name__ == "__main__":

    fm = FileManager("students.csv")

    if not fm.check_file():
        print("Stopping program.")
        exit()

    fm.create_output_folder()

    dl = DataLoader("students.csv")
    students = dl.load()
    dl.preview()

    analyser = GpaAnalyser(students)
    saver = ResultSaver(analyser.result, "output/result.json")

    report = Report(analyser, saver)
    report.generate()

    print("Report complete.")