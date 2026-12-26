from analytics import (
    show_top_students,
    show_application_statistics,
    show_eligible_students
)
from students import add_student, view_students, delete_student
from companies import add_company, view_companies
from jobs import add_job, view_jobs
from applications import (
    apply_job,
    update_status,
    view_applications
)
from reports import (
    placement_summary,
    company_report,
    department_report
)


def main():
    while True:
        print("\n" + "=" * 45)
        print(" PLACEMENT MANAGEMENT SYSTEM")
        print("=" * 45)

        print("""
1. Add Student
2. View Students
3. Delete Student

4. Add Company
5. View Companies

6. Add Job
7. View Jobs

8. Apply for Job
9. Update Application Status
10. View Applications

11. Placement Summary
12. Company Report
13. Department Report
14. Student Ranking
15. Application Statistics
16. Eligible Students

0. Exit
""")

        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                add_student()
            elif choice == "2":
                view_students()
            elif choice == "3":
                delete_student()
            elif choice == "4":
                add_company()
            elif choice == "5":
                view_companies()
            elif choice == "6":
                add_job()
            elif choice == "7":
                view_jobs()
            elif choice == "8":
                apply_job()
            elif choice == "9":
                update_status()
            elif choice == "10":
                view_applications()
            elif choice == "11":
                placement_summary()
            elif choice == "12":
                company_report()
            elif choice == "13":
                department_report()
            elif choice == "14":
                show_top_students()
            elif choice == "15":
                show_application_statistics()
            elif choice == "16":
                show_eligible_students()
            elif choice == "0":
                print("Thank you!")
                break
            else:
                print("Invalid choice.")

        except Exception as error:
            print("Operation failed:", error)


if __name__ == "__main__":
    main()
