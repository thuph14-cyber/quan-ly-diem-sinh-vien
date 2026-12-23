
# 1. Khai báo thư viện
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt


# 2. Tạo dữ liệu sinh viên
data = {
    "Họ tên": [
        "Nguyễn Văn An",
        "Nguyễn Gia Bảo",
        "Trần Thị Bình",
        "Lê Minh Châu",
        "Phạm Quốc Đạt",
        "Hoàng Thu Hà",
        "Đặng Ngọc Linh",
        "Võ Thanh Nam",
        "Bùi Minh Quân",
        "Đỗ Khánh Vy"
    ],
    "Điểm chuyên cần": [7, 8, 10, 7, 9, 8, 6, 5, 10, 9],
    "Điểm giữa kỳ": [6, 7, 9, 6, 8, 7, 5, 4, 9, 8],
    "Điểm cuối kỳ": [6, 8, 9, 7, 8, 8, 4, 5, 10, 9]
}

df = pd.DataFrame(data)


# 3. Tính điểm tổng kết
df["Điểm tổng kết"] = (
    df["Điểm chuyên cần"] * 0.2
    + df["Điểm giữa kỳ"] * 0.3
    + df["Điểm cuối kỳ"] * 0.5
).round(2)


# 4. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xếp loại"] = df["Điểm tổng kết"].apply(xep_loai)


# 5. Tạo giao diện ứng dụng
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

st.subheader("Bảng điểm sinh viên")
st.dataframe(df, use_container_width=True)


# 6. Thống kê kết quả
diem_trung_binh = df["Điểm tổng kết"].mean()
diem_cao_nhat = df["Điểm tổng kết"].max()
diem_thap_nhat = df["Điểm tổng kết"].min()
so_sv_dat = (df["Điểm tổng kết"] >= 5).sum()

sv_cao_nhat = df[df["Điểm tổng kết"] == diem_cao_nhat]["Họ tên"].tolist()
sv_thap_nhat = df[df["Điểm tổng kết"] == diem_thap_nhat]["Họ tên"].tolist()

st.subheader("Thống kê kết quả học tập")

cot1, cot2, cot3, cot4 = st.columns(4)
cot1.metric("Điểm trung bình", round(diem_trung_binh, 2))
cot2.metric("Điểm cao nhất", diem_cao_nhat)
cot3.metric("Điểm thấp nhất", diem_thap_nhat)
cot4.metric("Số sinh viên đạt", so_sv_dat)

st.write("Sinh viên có điểm cao nhất:", ", ".join(sv_cao_nhat))
st.write("Sinh viên có điểm thấp nhất:", ", ".join(sv_thap_nhat))


# 7. Tra cứu thông tin sinh viên
st.subheader("Tra cứu sinh viên")

ten_sv = st.selectbox("Chọn sinh viên", df["Họ tên"])
thong_tin = df[df["Họ tên"] == ten_sv].iloc[0]

st.write("Họ tên:", thong_tin["Họ tên"])
st.write("Điểm chuyên cần:", thong_tin["Điểm chuyên cần"])
st.write("Điểm giữa kỳ:", thong_tin["Điểm giữa kỳ"])
st.write("Điểm cuối kỳ:", thong_tin["Điểm cuối kỳ"])
st.write("Điểm tổng kết:", thong_tin["Điểm tổng kết"])
st.write("Xếp loại:", thong_tin["Xếp loại"])


# 8. Vẽ biểu đồ
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(12, 6))
ax.bar(df["Họ tên"], df["Điểm tổng kết"])
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

st.pyplot(fig)


# 9. Thông tin người tạo
st.caption("Võ Ngọc Thúy Hà | MSSV: 051308011114")
