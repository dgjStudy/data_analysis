import pandas as pd # 데이터프레임 분석에 최적화 된 라이브러리
import matplotlib.pyplot as plt # pip install matplotlib

file_path = 'data/seoul_stores.csv'

stores = pd.read_csv(file_path, encoding='cp949') # 원본 파일이 cp949 기반으로 저장되어 있으므로, 이를 기반으로 인코딩 적어줘야 함.

# 한글로 된 컬럼명 모두 영문명으로 변환
stores = stores.rename(
    columns={
           '기준_년분기_코드':'year_code',
           '자치구_코드':'loc_code',
           '자치구_코드_명':'loc_code_name',
           '서비스_업종_코드':'service_code',
           '서비스_업종_코드_명':'service_code_name',
           '점포_수':'stores_count',
           '유사_업종_점포_수':'stores_like_count',
           '개업_율':'open_per',
           '개업_점포_수':'open_count',
           '폐업_률':'close_per',
           '폐업_점포_수':'close_per',
           '프랜차이즈_점포_수':'stores_fren_count'
    }
)

# 서비스 업종 코드가 200019인 pc방 관련 데이터만 필터링
pc_data = stores[stores['service_code'] == 'CS200019']

# print(pc_data) # 675개 데이터, 12개의 지표

# 년-분기 별 전체 추이 확인
# 년 분기 별로 묶고, 그 안의 stores_count값을 sum으로 모두 합한다.
pc_data_year = pc_data.groupby(['year_code'])['stores_count'].sum().reset_index()
print(pc_data_year)

# 지역별 전체 pc방 점포수 확인
# 지역 코드-지역명 단위로 묶고 sum으로 합한다.
# 지역 코드와 지역명이 1:1 대응되므로 이런 방식으로 묶는게 가능함.
pc_data_loc = pc_data.groupby(['loc_code', 'loc_code_name'])['stores_count'].sum().reset_index()
print(pc_data_loc)

# pyplot을 통한 데이터 시각화 단계
# plt라는 이름으로 불러온 pyplot 라이브러리에 데이터 및 관련 설정을 작성
plt.rcParams['font.family'] = 'Malgun Gothic' # 그래프가 그려질 폰트 설정(한글 맞춤)(* 내 기억상으론 폰트 맞추는 코드가 이런 식이 아니었었는데, 다른 방법이 있는거야?)

# 선형 그래프 그리기
plt.figure(figsize=(10, 5)) # 그래프가 그려질 영역의 크기 설정
plt.plot(pc_data_year['year_code'].astype(str), pc_data_year['stores_count'], marker='o') # 데이터가 그려질 기준 및 마커 여부(점) 지정. x-y순
# 제목, x축 제목, y축 제목
plt.title('연도-분기별 PC방 점포수 추이') 
plt.xlabel('년-분기')
plt.ylabel('점포수')
plt.xticks(rotation=45) # x축 항목 기울임 적용(서로 겹치면 안되니까)

# 막대형 그래프 그리기
plt.figure(figsize=(12, 6))
plt.bar(pc_data_loc['loc_code_name'], pc_data_loc['stores_count']) # bar형 그래프 기준 설정. x-y순
plt.title('자치구별 PC방 점포수')
plt.xlabel('자치구')
plt.ylabel('점포수')
plt.xticks(rotation=45)

plt.show()