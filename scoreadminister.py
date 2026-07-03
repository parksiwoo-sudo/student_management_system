class Subject:
        def __init__(self,name,credit,grade):
            self.name=name
            self.credit=credit
            self.grade=grade
class Student:
        def __init__(self,name,year,major,student_id):
            self.name=name
            self.year=year
            self.major=major
            self.student_id=student_id
            self.subjects=[]
        
        def add_subject(self,subject):
            self.subjects.append(subject)

        def pop_subject(self,index):
            self.subjects.pop(index)
            
        def calculate_gpa(self):
            grade_sum=0
            credit_sum=0
            grade_table = {"A+": 4.5,"A": 4.0,"B+": 3.5,"B": 3.0,"C+": 2.5,"C": 2.0,"D+": 1.5,"D": 1.0,"F": 0.0}
            for subject in self.subjects:
                grade_sum+=grade_table[subject.grade]*subject.credit
                credit_sum+=subject.credit
            gpa=grade_sum/credit_sum
            return gpa

        def show_info(self):
            print(f"이름: {self.name}\n")
            print(f"학과: {self.major}\n")
            print(f"학번: {self.student_id}\n")
            print(f"과목:\n")
            for subject in self.subjects:
                print(f"{subject.name}({subject.credit},{subject.grade})\n")
                

def studentask():
        print("1. 학생정보보기")
        print("2. 과목 추가")
        print("3. 과목 삭제")
        print("4. GPA 계산")
        print("5. 메뉴로 되돌아가기")

        choice3=input("원하는 옵션을 선택하시오: ")
        return choice3  
students=[]
while(True):
        print("==================================\n")
        print("      성적 관리 프로그램\n")
        print("==================================\n")
        print("1. 학생 등록\n")
        print("2. 학생 조회\n")
        print("3. 학생 삭제\n")
        print("4. 학생 선택\n")
        print("0. 종료\n\n")
        choice1=input("메뉴 선택 >")
      
        if choice1=="1":
            name=input("이름:")
            year=input("학년:")
            major=input("학과:")
            student_id=input("학번:")

            new_student=Student(name,year,major,student_id)
            students.append(new_student)
        elif choice1=="2":
            for student in students:
                print(f"{student.name}| {student.year}학년| {student.major}| {student.student_id}")
        elif choice1=="3":
            number=1
            for student in students:
                print(f"{number}.{student.name}\n")
                number+=1
            students.pop(int(input("삭제할 학생 번호를 입력하시오:"))-1)
          
        elif choice1=="4":
            number=1
            for student in students:
                print(f"{number}.{student.name}\n")
                number+=1
            choice2=int(input("선택할 학생 번호를 입력하시오: "))
            selected_student=students[choice2-1]
            while(True):
                match studentask():
                    case "1":
                        selected_student.show_info()
                    case "2":
                        subject_name=input("추가할 과목의 이름을 쓰시오: ")
                        subject_credit=int(input("추가할 과목의 학점을 쓰시오: "))
                        subject_grade=input("추가할 과목의 점수를 쓰시오: ")
                        subject_foradd=Subject(subject_name,subject_credit,subject_grade)
                        selected_student.add_subject(subject_foradd)
                    case "3":
                        for subject in selected_student.subjects:
                            print(f"{subject.name}|{subject.credit}학점|{subject.grade}\n")
                        subject_forremove=int(input("삭제할 번호를 입력하시오: "))
                        selected_student.pop_subject(subject_forremove-1)
                    case "4":
                        print(f"{selected_student.name}학생의 gpa: {selected_student.calculate_gpa()}")
                    case "5":
                          break
        elif choice1=="0":
            break
        else:
            pass #예외처리