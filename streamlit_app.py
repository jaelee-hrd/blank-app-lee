import streamlit as st  # Streamlit 라이브러리 import
import pandas as pd  # 데이터프레임 생성용
import numpy as np  # 숫자 배열 생성용
from datetime import datetime, time  # 날짜/시간 관련 기능

# ====== 페이지 기본 설정 ======
st.set_page_config(page_title="Streamlit 요소 모음", layout="wide")

# ====== 제목 영역 ======
st.title("📚 Streamlit UI 요소 모음")
st.markdown("---")
st.markdown("**Streamlit의 주요 UI 요소들과 사용 예시를 모아놓은 페이지입니다. 각 요소별로 실제 동작하는 예제를 제공합니다.**")
st.markdown("---")

# ====== 1. 텍스트 요소 (Text Elements) ======
with st.expander("📝 텍스트 요소", expanded=True):
    st.subheader("1-1. 제목과 텍스트")
    
    col1, col2 = st.columns(2)  # 두 개의 열로 나누기
    
    with col1:
        st.write("**st.title()** - 페이지 제목 (가장 큰 제목)")
        st.code("st.title('제목 텍스트')", language="python")
    
    with col2:
        st.write("**st.header()** - 섹션 제목 (큰 제목)")
        st.code("st.header('섹션 제목')", language="python")
    
    st.write("---")
    
    st.subheader("1-2. 다양한 텍스트 표현")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**st.markdown()**")
        st.markdown("*기울임* **굵음** `코드`")
        st.code("st.markdown('*기울임* **굵음** `코드`')", language="python")
    
    with col2:
        st.markdown("**st.text()**")
        st.text("평문 텍스트 - 마크다운 미지원")
        st.code("st.text('평문 텍스트')", language="python")
    
    with col3:
        st.markdown("**st.code()**")
        st.code("print('코드 표시')", language="python")
        st.code("st.code(\"print('코드')\", language='python')", language="python")
    
    st.write("---")
    st.subheader("1-3. 정보 및 경고 메시지")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.success("✅ 성공!")
        st.code("st.success('성공!')", language="python")
    
    with col2:
        st.info("ℹ️ 정보입니다")
        st.code("st.info('정보')", language="python")
    
    with col3:
        st.warning("⚠️ 경고입니다")
        st.code("st.warning('경고')", language="python")
    
    with col4:
        st.error("❌ 오류입니다")
        st.code("st.error('오류')", language="python")

# ====== 2. 입력 요소 (Input Elements) ======
with st.expander("🎮 입력 요소", expanded=True):
    
    # 버튼
    st.subheader("2-1. 버튼 (Button)")
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🔘 일반 버튼을 눌러보세요"):
            st.write("버튼이 클릭되었습니다!")
        st.code("if st.button('버튼 텍스트'):\n    st.write('클릭됨')", language="python")
    
    with col2:
        st.markdown("**st.button()** - 클릭 시 True 반환")
    
    st.write("---")
    
    # 체크박스
    st.subheader("2-2. 체크박스 (Checkbox)")
    col1, col2 = st.columns(2)
    
    with col1:
        agree = st.checkbox("✅ 동의합니다")
        if agree:
            st.write("동의를 선택하셨습니다!")
        st.code("st.checkbox('체크박스 텍스트')", language="python")
    
    with col2:
        st.markdown("**st.checkbox()** - True/False 값 반환")
    
    st.write("---")
    
    # 라디오 버튼
    st.subheader("2-3. 라디오 버튼 (Radio)")
    col1, col2 = st.columns(2)
    
    with col1:
        radio_choice = st.radio(
            "🔴 선택지를 고르세요",
            ["옵션 1", "옵션 2", "옵션 3"]
        )
        st.write(f"선택된 옵션: {radio_choice}")
        st.code("st.radio('질문', ['옵션1', '옵션2'])", language="python")
    
    with col2:
        st.markdown("**st.radio()** - 하나만 선택 가능")
    
    st.write("---")
    
    # 드롭다운 (Select Box)
    st.subheader("2-4. 드롭다운 (Select Box)")
    col1, col2 = st.columns(2)
    
    with col1:
        selected = st.selectbox(
            "📋 드롭다운에서 선택하세요",
            ["서울", "부산", "대구", "인천", "광주"]
        )
        st.write(f"선택된 도시: {selected}")
        st.code("st.selectbox('질문', ['선택지1', '선택지2'])", language="python")
    
    with col2:
        st.markdown("**st.selectbox()** - 드롭다운 메뉴에서 선택")
    
    st.write("---")
    
    # 다중 선택 (Multi Select)
    st.subheader("2-5. 다중 선택 (Multi Select)")
    col1, col2 = st.columns(2)
    
    with col1:
        multi = st.multiselect(
            "🎨 여러 개를 선택하세요",
            ["빨강", "파랑", "초록", "노랑", "보라"]
        )
        st.write(f"선택된 색상: {multi}")
        st.code("st.multiselect('질문', ['선택지1', '선택지2'])", language="python")
    
    with col2:
        st.markdown("**st.multiselect()** - 여러 개 선택 가능")
    
    st.write("---")
    
    # 슬라이더
    st.subheader("2-6. 슬라이더 (Slider)")
    col1, col2 = st.columns(2)
    
    with col1:
        age = st.slider(
            "🎚️ 나이를 선택하세요",
            min_value=0,
            max_value=100,
            value=25,
            step=1
        )
        st.write(f"선택된 나이: {age}")
        st.code("st.slider('질문', min_value=0, max_value=100)", language="python")
    
    with col2:
        st.markdown("**st.slider()** - 범위에서 값 선택")
    
    st.write("---")
    
    # 텍스트 입력
    st.subheader("2-7. 텍스트 입력 (Text Input)")
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("📝 이름을 입력하세요", placeholder="예: 홍길동")
        if name:
            st.write(f"입력된 이름: {name}")
        st.code("st.text_input('질문', placeholder='힌트')", language="python")
    
    with col2:
        st.markdown("**st.text_input()** - 한 줄 텍스트 입력")
    
    st.write("---")
    
    # 텍스트 영역
    st.subheader("2-8. 텍스트 영역 (Text Area)")
    col1, col2 = st.columns(2)
    
    with col1:
        comment = st.text_area("💬 의견을 입력하세요", height=100)
        if comment:
            st.write(f"입력된 의견: {comment}")
        st.code("st.text_area('질문', height=100)", language="python")
    
    with col2:
        st.markdown("**st.text_area()** - 여러 줄 텍스트 입력")
    
    st.write("---")
    
    # 숫자 입력
    st.subheader("2-9. 숫자 입력 (Number Input)")
    col1, col2 = st.columns(2)
    
    with col1:
        number = st.number_input(
            "🔢 숫자를 입력하세요",
            min_value=0,
            max_value=1000,
            value=50,
            step=10
        )
        st.write(f"입력된 숫자: {number}")
        st.code("st.number_input('질문', min_value=0, max_value=100)", language="python")
    
    with col2:
        st.markdown("**st.number_input()** - 숫자만 입력 가능")
    
    st.write("---")
    
    # 날짜 입력
    st.subheader("2-10. 날짜 및 시간 입력")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        date = st.date_input("📅 날짜를 선택하세요")
        st.write(f"선택된 날짜: {date}")
        st.code("st.date_input('질문')", language="python")
    
    with col2:
        selected_time = st.time_input("🕐 시간을 선택하세요")
        st.write(f"선택된 시간: {selected_time}")
        st.code("st.time_input('질문')", language="python")
    
    with col3:
        color = st.color_picker("🎨 색상을 선택하세요", "#00f900")
        st.write(f"선택된 색상: {color}")
        st.code("st.color_picker('질문', '#00f900')", language="python")

# ====== 3. 데이터 표시 요소 (Data Display) ======
with st.expander("📊 데이터 표시 요소", expanded=True):
    
    # 샘플 데이터 생성
    df = pd.DataFrame({
        '이름': ['가', '나', '다', '라', '마'],
        '점수': [85, 92, 78, 95, 88],
        '학년': [1, 2, 1, 3, 2]
    })
    
    st.subheader("3-1. 테이블 (Table) vs 데이터프레임 (DataFrame)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**st.table()** - 정적 테이블")
        st.table(df)
        st.code("st.table(df)", language="python")
    
    with col2:
        st.markdown("**st.dataframe()** - 상호작용 가능한 테이블")
        st.dataframe(df, use_container_width=True)
        st.code("st.dataframe(df)", language="python")
    
    st.write("---")
    
    # 메트릭
    st.subheader("3-2. 메트릭 (Metric) - 주요 수치 표시")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(label="💰 매출", value="$10,000", delta="+2.5%")
    
    with col2:
        st.metric(label="👥 사용자", value="1,234", delta="+123")
    
    with col3:
        st.metric(label="📈 성장률", value="45%", delta="-3.2%")
    
    with col4:
        st.metric(label="⭐ 별점", value="4.8", delta="+0.3")
    
    st.code("st.metric(label='제목', value='값', delta='+변화량')", language="python")
    
    st.write("---")
    
    # JSON 표시
    st.subheader("3-3. JSON 표시")
    
    json_data = {
        "이름": "홍길동",
        "나이": 30,
        "직업": "개발자",
        "기술": ["Python", "JavaScript", "SQL"]
    }
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.json(json_data)
    
    with col2:
        st.code("st.json(dictionary)", language="python")
        st.markdown("**st.json()** - JSON 형식으로 표시")

# ====== 4. 차트 요소 (Charts) ======
with st.expander("📈 차트 요소", expanded=True):
    
    # 샘플 차트 데이터
    chart_data = pd.DataFrame({
        '월': ['1월', '2월', '3월', '4월', '5월'],
        '매출': [100, 150, 120, 200, 180],
        '비용': [60, 80, 70, 100, 90]
    })
    
    st.subheader("4-1. 라인 차트 (Line Chart)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.line_chart(chart_data.set_index('월'))
    
    with col2:
        st.code(
            "st.line_chart(df.set_index('월'))",
            language="python"
        )
        st.markdown("**st.line_chart()** - 선 그래프 표시")
    
    st.write("---")
    
    st.subheader("4-2. 막대 차트 (Bar Chart)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.bar_chart(chart_data.set_index('월'))
    
    with col2:
        st.code(
            "st.bar_chart(df.set_index('월'))",
            language="python"
        )
        st.markdown("**st.bar_chart()** - 막대 그래프 표시")
    
    st.write("---")
    
    st.subheader("4-3. 영역 차트 (Area Chart)")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.area_chart(chart_data.set_index('월'))
    
    with col2:
        st.code(
            "st.area_chart(df.set_index('월'))",
            language="python"
        )
        st.markdown("**st.area_chart()** - 영역 그래프 표시")

# ====== 5. 레이아웃 요소 (Layout) ======
with st.expander("📐 레이아웃 요소", expanded=True):
    
    st.subheader("5-1. 컬럼 (Columns) - 수평 배치")
    st.markdown("페이지를 여러 열로 나누어 배치할 수 있습니다.")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("**1번 열**")
        st.write("이 영역은 1/3 너비입니다")
    
    with col2:
        st.markdown("**2번 열**")
        st.write("이 영역도 1/3 너비입니다")
    
    with col3:
        st.markdown("**3번 열**")
        st.write("이 영역도 1/3 너비입니다")
    
    st.code(
        "col1, col2, col3 = st.columns(3)\nwith col1:\n    st.write('내용')",
        language="python"
    )
    
    st.write("---")
    
    st.subheader("5-2. 탭 (Tabs) - 탭으로 구분")
    st.markdown("여러 콘텐츠를 탭으로 나누어 표시할 수 있습니다.")
    
    tab1, tab2, tab3 = st.tabs(["📊 탭 1", "📈 탭 2", "📉 탭 3"])
    
    with tab1:
        st.write("이것은 첫 번째 탭입니다")
        st.write("여기에 원하는 콘텐츠를 넣을 수 있습니다")
    
    with tab2:
        st.write("이것은 두 번째 탭입니다")
        st.line_chart(pd.DataFrame(np.random.randn(20, 2), columns=['A', 'B']))
    
    with tab3:
        st.write("이것은 세 번째 탭입니다")
        st.write("탭을 클릭해서 내용을 전환할 수 있습니다")
    
    st.code(
        "tab1, tab2, tab3 = st.tabs(['탭1', '탭2', '탭3'])\nwith tab1:\n    st.write('내용')",
        language="python"
    )
    
    st.write("---")
    
    st.subheader("5-3. 확장 가능한 섹션 (Expander)")
    st.markdown("내용을 숨겼다가 필요할 때만 펼칠 수 있습니다.")
    
    with st.expander("🔽 여기를 클릭해서 더보기"):
        st.write("숨겨진 내용이 여기에 표시됩니다!")
        st.code("with st.expander('제목'):\n    st.write('내용')", language="python")
    
    st.write("---")
    
    st.subheader("5-4. 컨테이너 (Container) - 영역 구분")
    
    container = st.container(border=True)  # 테두리가 있는 컨테이너
    with container:
        st.write("📦 이것은 컨테이너 내부의 내용입니다")
        st.write("경계선이 있는 영역으로 시각적으로 구분됩니다")
    
    st.code("container = st.container(border=True)\nwith container:\n    st.write('내용')", language="python")

# ====== 6. 사이드바 (Sidebar) ======
with st.expander("🔧 사이드바 (Sidebar)", expanded=True):
    st.markdown("**st.sidebar** - 페이지 왼쪽에 네비게이션 패널 생성")
    st.code(
        "with st.sidebar:\n    st.write('사이드바 내용')\n    option = st.selectbox('선택', ['옵션1', '옵션2'])",
        language="python"
    )
    st.write("👈 왼쪽 사이드바에 현재 이 페이지의 네비게이션 예제가 있습니다!")

# ====== 7. 파일 업로드 (File Upload) ======
with st.expander("📁 파일 업로드 (File Upload)", expanded=True):
    st.subheader("7-1. 파일 업로더")
    
    col1, col2 = st.columns(2)
    
    with col1:
        uploaded_file = st.file_uploader(
            "📤 파일을 선택하세요",
            type=['csv', 'xlsx', 'txt', 'pdf']
        )
        
        if uploaded_file is not None:
            st.write(f"✅ 파일명: {uploaded_file.name}")
            st.write(f"파일 크기: {uploaded_file.size} bytes")
    
    with col2:
        st.code(
            "st.file_uploader('텍스트', type=['csv', 'xlsx'])",
            language="python"
        )
        st.markdown("**st.file_uploader()** - 파일 업로드 기능")

# ====== 사이드바 네비게이션 ======
st.sidebar.title("🎯 페이지 네비게이션")
st.sidebar.markdown("---")

st.sidebar.info(
    "**📚 이 페이지에서 배우는 것:**\n\n"
    "- 텍스트 표시 (title, header, write)\n"
    "- 사용자 입력 받기 (button, selectbox, slider)\n"
    "- 데이터 시각화 (table, chart)\n"
    "- 페이지 레이아웃 (columns, tabs, expander)"
)

st.sidebar.markdown("---")

st.sidebar.subheader("🔗 유용한 링크")
st.sidebar.markdown("[📖 Streamlit 공식 문서](https://docs.streamlit.io/)")
st.sidebar.markdown("[💬 커뮤니티 포럼](https://discuss.streamlit.io/)")
st.sidebar.markdown("[🐛 이슈 리포트](https://github.com/streamlit/streamlit/issues)")

st.sidebar.markdown("---")
st.sidebar.caption("✨ Streamlit 마스터가 되기 위한 학습용 페이지입니다!")

