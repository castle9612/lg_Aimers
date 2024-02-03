## bant_submit 
MQL 구성 요소들 중 [1]Budget(예산), [2]Title(고객의 직책/직급), [3]Needs(요구사항), [4]Timeline(희망 납기일) 4가지 항목에 대해서 작성된 값의 비율

## customer_country 
고객의 국적
-> 국가 / 지역 / 주소로 분리하고 싶음 
-> 구체적일수록 가중치를 높게 

### problems
- 주소 데이터의 경우, 여러 언어가 혼재되어 있음. 
- "/"만으로 분리하고 싶음 
- 상세주소에 들어있는 "/" 거슬림 -> 문자열 뒤집으면 해결 

- 어떤건 ""안에 들어있고, 어떤건 "" 안에 안들어있음.. -> 별 영향 없는듯 ? 
* "." or "," 같은 값 거슬려.. -> 지워보기? // 안해도 잘 되나? 
* 첫번째 칸이 공백인 경우 칸이 잘 안맞음 -> 문자열 뒤집으면 해결됨 

*** 이메일 같은 값이 섞여 있음 어떻게 제거해야? 


## business_unit 
MQL 요청 상품에 대응되는 사업부



## com_reg_ver_win_rate 
Vertical Level 1, business unit, region을 기준으로 oppty 비율을 계산
## customer_idx 
고객의 회사명
## customer_type 
고객 유형
## enterprise 
Global 기업인지, Small/Medium 규모의 기업인지
## historical_existing_cnt 
이전에 Converted(영업 전환) 되었던 횟수
## id_strategic_ver 
(도메인 지식) 특정 사업부(Business Unit), 특정 사업 영역(Vertical Level1)에 대해 가중치를 부여
## it_strategic_ver 
(도메인 지식) 특정 사업부(Business Unit), 특정 사업 영역(Vertical Level1)에 대해 가중치를 부여
## idit_strategic_ver 
Id_strategic_ver이나 it_strategic_ver 값 중 하나라도 1의 값을 가지면 1 값으로 표현
## customer_job 
고객의 직업군
## lead_desc_length 
고객이 작성한 Lead Descriptoin 텍스트 총 길이
## inquiry_type 
고객의 문의 유형
## product_category 
요청 제품 카테고리
## product_subcategory 
요청 제품 하위 카테고리
## product_modelname 
요청 제품 모델명

    ## customer_country.1 
    담당 자사 법인명 기반의 지역 정보(대륙)
    ㄴ 중복 데이터 / customer_country

## customer_position 
고객의 회사 직책
## response_corporate 
담당 자사 법인명
## expected_timeline 
고객의 요청한 처리 일정
## ver_cus 
특정 Vertical Level 1(사업영역) 이면서 Customer_type(고객 유형)이 소비자(End##user)인 경우에 대한 가중치
## ver_pro 
특정 Vertical Level 1(사업영역) 이면서 특정 Product Category(제품 유형)인 경우에 대한 가중치
## ver_win_rate_x 
전체 Lead 중에서 Vertical을 기준으로 Vertical 수 비율과 Vertical 별 Lead 수 대비 영업 전환 성공 비율 값을 곱한 값
## ver_win_ratio_per_bu 
특정 Vertical Level1의 Business Unit 별 샘플 수 대비 영업 전환된 샘플 수의 비율을 계산
## business_area 
고객의 사업 영역
## business_subarea 
고객의 세부 사업 영역
## lead_owner 
영업 담당자 이름
## is_converted 
영업 성공 여부. True일 시 성공.