import streamlit as st

# 웹 페이지 제목 설정
st.title("🔢 세 정수 중 가장 큰 수 찾기")
st.write("세 개의 정수를 입력하면 가장 큰 수를 찾아줍니다.")

# 1단계: 스트림릿 위젯으로 숫자 입력받기
# value=0은 초기값, step=1은 정수 단위로 증감되도록 설정합니다.
num1 = st.number_input("첫 번째 정수를 입력하세요", value=0, step=1)
num2 = st.number_input("두 번째 정수를 입력하세요", value=0, step=1)
num3 = st.number_input("세 번째 정수를 입력하세요", value=0, step=1)

# 사용자 경험을 위해 '결과 보기' 버튼 추가
if st.button("가장 큰 수 찾기"):
    # 2단계: 기존 알고리즘 그대로 비교 연산 수행
    if num1 > num2:
        if num1 > num3:
            max_num = num1
        else:
            max_num = num3
    else:
        if num2 > num3:
            max_num = num2
        else:
            max_num = num3
            
    # 3단계: 결과를 스트림릿 화면에 예쁘게 출력
    st.success(f"🎉 입력한 수 중 가장 큰 수는 **{max_num}**입니다.")