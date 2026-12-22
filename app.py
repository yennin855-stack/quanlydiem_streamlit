import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN-Nguyễn Thị Yến Ni-051308011099")

data = [
    {"Họ tên": "Nguyễn Minh Anh", "Chuyên cần": 9.0, "Giữa kỳ": 8.0, "Cuối kỳ": 8.5},
    {"Họ tên": "Trần Hoàng Bảo", "Chuyên cần": 8.5, "Giữa kỳ": 7.0, "Cuối kỳ": 7.5},
    {"Họ tên": "Lê Thị Thu Hà", "Chuyên cần": 9.5, "Giữa kỳ": 9.0, "Cuối kỳ": 9.0},
    {"Họ tên": "Phạm Đức Huy", "Chuyên cần": 7.0, "Giữa kỳ": 5.5, "Cuối kỳ": 6.0},
    {"Họ tên": "Hoàng Khánh Linh", "Chuyên cần": 8.0, "Giữa kỳ": 6.5, "Cuối kỳ": 5.0},
    {"Họ tên": "Đỗ Gia Khiêm", "Chuyên cần": 6.5, "Giữa kỳ": 4.0, "Cuối kỳ": 4.5},
    {"Họ tên": "Vũ Ngọc Mai", "Chuyên cần": 9.0, "Giữa kỳ": 7.5, "Cuối kỳ": 8.0},
    {"Họ tên": "Bùi Tuấn Nam", "Chuyên cần": 7.5, "Giữa kỳ": 5.0, "Cuối kỳ": 4.0},
    {"Họ tên": "Ngô Phương Thảo", "Chuyên cần": 8.5, "Giữa kỳ": 8.5, "Cuối kỳ": 7.5},
    {"Họ tên": "Đặng Quốc Việt", "Chuyên cần": 8.0, "Giữa kỳ": 6.0, "Cuối kỳ": 6.5},
]

df = pd.DataFrame(data)
df["Tổng kết"] = (df["Chuyên cần"] * 0.1 + df["Giữa kỳ"] * 0.3 + df["Cuối kỳ"] * 0.6).round(2)

def xep_loai(diem):
    if diem >= 8.5: return "Giỏi"
    if diem >= 7.0: return "Khá"
    if diem >= 5.0: return "Trung bình"
    return "Yếu"

df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df[["Họ tên", "Chuyên cần", "Giữa kỳ", "Cuối kỳ", "Tổng kết", "Xếp loại"]], use_container_width=True, hide_index=True)

diem_tb = df["Tổng kết"].mean()
sv_max = df.loc[df["Tổng kết"].idxmax()]
sv_min = df.loc[df["Tổng kết"].idxmin()]
so_dat = int((df["Tổng kết"] >= 5.0).sum())

st.subheader("Thống kê chung của lớp")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Cao nhất", f"{sv_max['Tổng kết']:.2f}", sv_max["Họ tên"])
c3.metric("Thấp nhất", f"{sv_min['Tổng kết']:.2f}", sv_min["Họ tên"])
c4.metric("Số sinh viên đạt", f"{so_dat} / {len(df)}")

st.subheader("Tra cứu chi tiết")
ten = st.selectbox("Chọn sinh viên:", df["Họ tên"].tolist())
sv = df[df["Họ tên"] == ten].iloc[0]
d1, d2, d3, d4, d5 = st.columns(5)
d1.metric("Chuyên cần", sv["Chuyên cần"])
d2.metric("Giữa kỳ", sv["Giữa kỳ"])
d3.metric("Cuối kỳ", sv["Cuối kỳ"])
d4.metric("Tổng kết", sv["Tổng kết"])
d5.metric("Xếp loại", sv["Xếp loại"])

st.subheader("Biểu đồ cột điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.set_ylim(0, 10.5)
ax.axhline(5.0, color="red", linestyle="--")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
st.pyplot(fig)

st.markdown("---")
st.markdown('<p style="font-size:12px;color:gray;text-align:center;">Người tạo: Nguyễn Thị Yến Ni | MSSV: 051308011099 | Lớp: 0120080103165</p>', unsafe_allow_html=True)
