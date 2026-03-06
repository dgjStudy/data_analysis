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

plt.show()