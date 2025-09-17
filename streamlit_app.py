import streamlit as st
import random

def assign_teams(students, team_sizes, male_students=None, distribute_males=False):
    # 자퇴생 6번을 제외한 사용 가능한 학생 목록 생성
    # students는 1부터 18까지 모두 포함하고, 여기서 6번만 제외합니다.
    available_students = [s for s in students if s != 6]
    random.shuffle(available_students) # 학생들을 무작위로 섞습니다.

    teams = [[] for _ in team_sizes] # 각 조를 빈 리스트로 초기화합니다.
    
    # 남학생 분배 기능이 활성화된 경우
    if distribute_males and male_students:
        males_to_assign = male_students[:] # 남학생 목록 복사 (원본 훼손 방지)
        random.shuffle(males_to_assign) # 남학생들도 무작위로 섞습니다.
        
        # 각 팀에 남학생 한 명씩 배정 시도
        for i in range(len(teams)):
            if males_to_assign: # 배정할 남학생이 남아 있다면
                male_student = males_to_assign.pop(0) # 남학생 한 명을 꺼냅니다.
                teams[i].append(male_student) # 해당 남학생을 현재 조에 추가합니다.
                
                # available_students에서도 해당 남학생을 제거하여 중복 배정을 방지합니다.
                if male_student in available_students:
                    available_students.remove(male_student)
    
    # 남은 학생들을 각 조의 정원에 맞게 배정
    student_index = 0
    for i in range(len(teams)):
        while len(teams[i]) < team_sizes[i] and student_index < len(available_students):
            teams[i].append(available_students[student_index])
            student_index += 1
            
    return teams

st.title("1-5반 모둠 배정")

# 전체 학생 번호 (1번부터 18번까지)
# 6번은 함수 내에서 제외되므로 여기서는 모든 번호를 포함합니다.
# range(1, 19)는 1부터 18까지의 숫자를 생성합니다.
all_students_initial = list(range(1, 19)) # 1번부터 18번까지, 총 18명의 학생을 대상으로 시작

# 남학생 번호 (문제에서 주어진대로)
male_students_list = [4, 5, 7, 12]

st.header("모둠 인원 선택")
team_option = st.radio(
    "어떤 방식으로 모둠을 구성하시겠습니까?",
    ("6명, 6명, 5명 (총 3개 조)", "4명, 4명, 4명, 5명 (총 4개 조)")
)

if team_option == "6명, 6명, 5명 (총 3개 조)":
    team_sizes = [6, 6, 5]
    num_teams = 3
else: # "4명, 4명, 4명, 5명 (총 4개 조)"
    team_sizes = [4, 4, 4, 5]
    num_teams = 4

st.header("남학생 분배 옵션 (선택 사항)")
distribute_males_option = st.checkbox("각 조에 남학생 1명씩 배정 (4번, 5번, 7번, 12번)")

if st.button("모둠 배정 시작"):
    st.subheader(f"선택된 모둠 구성: {team_option}")
    
    # assign_teams 함수에 1번부터 18번까지의 학생 목록을 넘겨주면, 함수 내에서 6번을 제외합니다.
    teams = assign_teams(all_students_initial, team_sizes, male_students_list, distribute_males_option)

    # 배정된 총 학생 수 확인 (디버깅용)
    total_assigned_students = sum(len(team) for team in teams)
    st.info(f"총 배정된 학생 수: {total_assigned_students}명 (6번 제외 17명)")

    for i, team in enumerate(teams):
        st.write(f"### {i+1}조: {sorted(team)}")

st.markdown("---")
st.write("Streamlit 앱을 실행하려면, 이 코드를 `app.py`와 같은 이름으로 저장하고 터미널에서 `streamlit run app.py` 명령어를 실행하세요.")
