class Subject:
        def __init__(self,name,credit,grade):
            self.name=name
            self.credit=credit
            self.grade=grade

grade_table = {"A+": 4.5,"A": 4.0,"B+": 3.5,"B": 3.0,"C+": 2.5,"C": 2.0,"D+": 1.5,"D": 1.0,"F": 0.0}          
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
            for subject in self.subjects:
                grade_sum+=grade_table[subject.grade]*subject.credit
                credit_sum+=subject.credit
            if credit_sum == 0:
                    return 0
            else:
                gpa=grade_sum/credit_sum
                return gpa

        def show_info(self):
            print(f"이름: {self.name}\n")
            print(f"학과: {self.major}\n")
            print(f"학번: {self.student_id}\n")
            print(f"과목:\n")
            number=1
            if len(self.subjects)==0:
                print("아직 등록된 과목이 없습니다 !\n")
            else:
                for subject in self.subjects:
                    print(f"{number}. {subject.name}({subject.credit}학점,{subject.grade})\n")
                    number+=1
                

def studentask():
        while(True):
            try:
                print("1. 학생정보보기\n")
                print("2. 과목 추가\n")
                print("3. 과목 삭제\n")
                print("4. GPA 계산\n")
                print("5. 메뉴로 되돌아가기\n")
                while(True):
                    choice3=int(input("원하는 옵션을 선택하시오: "))
                    if choice3<1 or choice3>5:
                        print("잘못된 숫자입니다 !\n")
                    else:
                        break
                break
            except ValueError:
                print("숫자를 입력하세요 !\n")
        
        return choice3  
grade_lists=["F","A+","A","B+","B","C+","C","D+","D"]
students=[]
while(True):
    try:
        print("==================================\n")
        print("      성적 관리 프로그램\n")
        print("==================================\n")
        print("1. 학생 등록\n")
        print("2. 학생 조회\n")
        print("3. 학생 삭제\n")
        print("4. 학생 선택\n")
        print("0. 종료\n\n")
        choice1=int(input("메뉴 선택 >"))
        
      
        if choice1==1:
            while(True):
                name=input("이름: ").strip()
                if not name:
                    print("이름을 입력하세요!\n")
                elif not name.isalpha():
                    print("이름은 문자만 입력하세요!\n")
                else:
                    break
        
            while(True):   
                try:      
                    year=int(input("학년:"))
                    if year not in [1,2,3,4]:
                         print(f"{year}학년은 존재하지 않습니다 !\n")
                    else:
                         break
                except ValueError:
                     print("숫자를 입력하세요 !\n")
   
            while True:
                major = input("학과: ").strip()

                if major.isalpha():
                    break
                else:
                    print("학과명을 올바르게 입력하세요!\n")

            while(True):
                 try:
                    student_id=int(input("학번:"))
                    if len(str(student_id)) !=8:
                         print("학번을 올바르게 입력하세요 !\n")
                    else:
                         break
                 except ValueError:
                    print("숫자로 입력하세요 !\n")
                 
                 

            new_student=Student(name,year,major,student_id)
            students.append(new_student)
        elif choice1==2:
            if not students:
                 print("현재 등록된 학생이 없습니다 !\n")
            else:
                for student in students:
                    print(f"{student.name} | {student.year}학년 | {student.major} | {student.student_id}")
        elif choice1==3:
            if not students:
                 print("현재 삭제할 학생이 없습니다 !\n")
            else:
                number=1
                for student in students:
                    print(f"{number}.{student.name}\n")
                    number+=1
                while(True):   
                    try:
                        delete_number=int(input("삭제할 학생 번호를 입력하시오:"))-1
                        if delete_number+1<1 or delete_number+1>len(students):
                            print("존재하지 않는 학생 번호입니다 !\n")
                        else:
                             students.pop(delete_number)
                             break
                    except ValueError:
                         print("숫자를 입력하세요 !\n")
                    
        elif choice1==4:
            
            if not students:
                print("선택할 학생이 없습니다 !\n")
            else:
                number=1
                for student in students:
                    print(f"{number}.{student.name}\n")
                    number+=1
                
                while(True):   
                    try:
                        choice2=int(input("선택할 학생 번호를 입력하시오: "))-1
                        if choice2+1<1 or choice2+1>len(students):
                            print("존재하지 않는 학생 번호입니다 !\n")
                        else:
                            selected_student=students[choice2]
                            break
                    except ValueError:
                         print("숫자를 입력하세요 !\n")
                
                while(True):
                    print(f"{selected_student.name}")
                    match studentask():
                        case 1:
                            selected_student.show_info()
                        case 2:
                            while(True):
                                subject_name=input("추가할 과목의 이름을 쓰시오: ").strip()
                                if subject_name.isalpha():
                                    break
                                else:
                                    print("과목을 정확히 입력하세요 !\n")
                            while(True):
                                try:
                                    subject_credit=int(input("추가할 과목의 학점을 쓰시오: "))
                                    if subject_credit<=0:
                                        print("학점을 제대로 입력하세요 !\n")
                                    else:
                                        break
                                except ValueError:
                                    print("학점을 숫자로 입력하세요 !\n")
                            while(True):
                                subject_grade=input("추가할 과목의 점수를 쓰시오: ")
                                
                                if subject_grade not in grade_lists:
                                    print("존재하지 않는 등급입니다 !\n")
                                    print("|등급리스트|\n ")
                                    for grade_list in grade_lists:
                                        print(f"{grade_list} |",end="")
                                    print("\n위 리스트 중 하나를 입력하세요 !")
                                else:
                                    break   
                            subject_foradd=Subject(subject_name,subject_credit,subject_grade)
                            selected_student.add_subject(subject_foradd)
                                   
                        case 3:
                            if not selected_student.subjects:
                                print("현재 삭제할 과목이 존재하지 않습니다 !")
                            else:
                                number=1
                                for subject in selected_student.subjects:
                                    print(f"{number}.{subject.name}|{subject.credit}학점|{subject.grade}\n")
                                    number+=1
                                while(True):
                                    try:    
                                        while(True):
                                            subject_forremove=int(input("삭제할 번호를 입력하시오: "))
                                            if subject_forremove<1 or subject_forremove>len(selected_student.subjects):
                                                print("등록되지 않은 번호입니다 !")
                                            else:
                                                break
                                        selected_student.pop_subject(subject_forremove-1)
                                        break
                                    except ValueError:
                                        print("번호를 숫자로 입력하세요 !")
                        
                        case 4:
                            if not selected_student.subjects:
                                print("현재 과목이 존재하지 않습니다 !")
                            else:
                                print(f"{selected_student.name}학생의 gpa: {selected_student.calculate_gpa()}")
                        case 5:
                            break
        elif choice1==0:
            break
        else:
            print("잘못된 옵션 숫자입니다 !")
    except ValueError:
                print("숫자를 입력하세요 !")
   