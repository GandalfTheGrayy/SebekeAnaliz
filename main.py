import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

file_path = 'power consumption.csv'
data = pd.read_csv(file_path)

data.columns = data.columns.str.strip()

data['DateTime'] = pd.to_datetime(data['DateTime'], format='%d-%m-%Y %H:%M', errors='coerce')

data['Date'] = data['DateTime'].dt.date
data['Hour'] = data['DateTime'].dt.hour

st.title("Enerji Tüketimi Dashboard")

st.write("Veri Setinden İlk Beş Satır:")
st.dataframe(data.head())

zones = ['Zone 1', 'Zone 2', 'Zone 3']
selected_zone = st.sidebar.selectbox('Bölge Seçiniz:', zones)

zone_data = data[['Date', 'Hour', 'Temperature', selected_zone]].rename(columns={selected_zone: 'Consumption'})

dates = zone_data['Date'].unique()
selected_date = st.sidebar.selectbox('Tarih Seçiniz:', dates)

filtered_data = zone_data[zone_data['Date'] == selected_date]

st.write(f"Seçilen Bölge: {selected_zone}, Seçilen Tarih: {selected_date}")
st.dataframe(filtered_data)

fig1, ax1 = plt.subplots()
ax1.scatter(filtered_data['Consumption'], filtered_data['Temperature'], color='blue', alpha=0.6)
ax1.set_title("Tüketim ve Sıcaklık Dağılımı")
ax1.set_xlabel("Tüketim")
ax1.set_ylabel("Sıcaklık")
st.pyplot(fig1)

st.text_input("Grafik 1 Yorum: Bu grafik, tüketim miktarı ile sıcaklık arasındaki ilişkiyi gösterir. Grafikte her bir nokta, belirli bir saatteki tüketim ve sıcaklık değerini temsil eder. Sıcaklık arttıkça tüketimin nasıl değiştiği analiz edilebilir.")

fig2, ax2 = plt.subplots()
filtered_data.groupby('Hour')['Consumption'].mean().plot(kind='bar', ax=ax2, color='green')
ax2.set_title("Saatlik Ortalama Tüketim")
ax2.set_xlabel("Saat")
ax2.set_ylabel("Tüketim")
st.pyplot(fig2)

st.text_input("Grafik 2 Yorum: Bu grafik, gün içindeki saatlik ortalama tüketimi gösterir. Her bir çubuk, belirli bir saatteki ortalama tüketim miktarını temsil eder. Tüketimin hangi saatlerde zirve yaptığı veya azaldığı incelenebilir.")

fig3, ax3 = plt.subplots()
ax3.hist(filtered_data['Consumption'], bins=15, color='purple', edgecolor='black')
ax3.set_title("Tüketim Dağılımı")
ax3.set_xlabel("Tüketim")
ax3.set_ylabel("Frekans")
st.pyplot(fig3)

st.text_input("Grafik 3 Yorum: Bu grafik, enerji tüketiminin farklı seviyelerdeki frekansını gösterir. Grafikteki sütunlar, belirli bir tüketim aralığında kaç defa tüketim yapıldığını ifade eder. Tüketim değerlerinin hangi aralıkta yoğunlaştığını anlamak için kullanılabilir.")

daily_consumption = data.groupby('Date')[[zone for zone in zones]].sum().loc[selected_date]
fig4, ax4 = plt.subplots()
ax4.pie(daily_consumption, labels=zones, autopct='%1.1f%%', startangle=90)
ax4.set_title("Bölgesel Günlük Tüketim Dağılımı")
st.pyplot(fig4)

st.text_input("Grafik 4 Yorum: Bu pasta grafiği, seçilen gün için Zone 1, Zone 2 ve Zone 3 bölgelerinin toplam enerji tüketimlerini oran olarak gösterir. Hangi bölgenin enerji tüketiminin daha yüksek olduğu kolayca görülebilir.")

comment = st.text_input("Bu veri seti hakkındaki genel düşüncelerinizi yazınız:")
if comment:
    st.write("Yorumunuz:")
    st.write(comment)
