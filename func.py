#df_country_1의 글자의 ".",",",공백을 ""로 바꾸기
df_country_1 = df_country_1.apply(lambda x: x.str.replace(".", ""))
df_country_1 = df_country_1.apply(lambda x: x.str.replace(",", ""))
df_country_1 = df_country_1.apply(lambda x: x.str.replace(" ", ""))

# df_country_1의 글자를 뒤집기
df_country_1 = df_country_1.apply(lambda x: x.str[::-1])
# df_country_1을 "/"로 나누어 dataframe으로 만들기
df_country_1 = df_country_1['customer_country'].str.split("/", expand=True)
# df_country_1의 글자를 다시 뒤집기
df_country_1 = df_country_1.apply(lambda x: x.str[::-1])
# 0~2열까지만 사용하기
df_country_1 = df_country_1.iloc[:, 0:3]
# 열 이름을 바꾸기
df_country_1.columns = ['Country', 'City', 'Address']

df_country_1.head(200)  