import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Cấu hình trang
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")

# 1. Tiêu đề
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 2. Tạo dữ liệu
data = {
    'Họ và tên': ['Nguyên', 'Cẩm', 'Anh', 'Ngọc', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [9.0, 9.0, 4.0, 9.5, 6.0, 6.0, 8.5, 7.5, 8.0, 8.5],
    'Giữa kỳ':    [8.5, 7.0, 6.5, 9.0, 7.0, 5.5, 8.0, 6.5, 7.5, 9.0],
    'Cuối kỳ':    [8.0, 8.0, 6.5, 9.0, 6.0, 6.0, 8.5, 7.0, 8.5, 9.5]
}
df = pd.DataFrame(data)
df['Tong_ket'] = (0.2 * df['Chuyên cần'] + 0.3 * df['Giữa kỳ'] + 0.5 * df['Cuối kỳ']).round(2)

def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# 3. Hiển thị bảng điểm
st.subheader("Bảng điểm 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)

# 4. Thống kê
st.subheader("Thống kê chung")
diem_tb = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_dat = (df['Tong_ket'] >= 5.0).sum()

col1, col2 = st.columns(2)
col1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
col2.metric("Số sinh viên đạt (≥ 5.0)", f"{so_dat}/10")

st.write(f"🏆 **Cao nhất:** {sv_max['Họ và tên']} ({sv_max['Tong_ket']} điểm)")
st.write(f"⚠️ **Thấp nhất:** {sv_min['Họ và tên']} ({sv_min['Tong_ket']} điểm)")

# 5. Selectbox tra cứu từng sinh viên
st.subheader("Tra cứu thông tin sinh viên")
ten_chon = st.selectbox("Chọn một sinh viên:", df['Họ và tên'])
sv_chon = df[df['Họ và tên'] == ten_chon].iloc[0]

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv_chon['Chuyên cần'])
c2.metric("Giữa kỳ", sv_chon['Giữa kỳ'])
c3.metric("Cuối kỳ", sv_chon['Cuối kỳ'])
c4.metric("Tổng kết", sv_chon['Tong_ket'])
c5.metric("Xếp loại", sv_chon['Xep_loai'])

# 6. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4))
ax.barh(df['Họ và tên'], df['Tong_ket'], color='#4A90E2')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Sinh viên')
ax.set_title('Điểm tổng kết của 10 sinh viên')
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

# 7. Thông tin người tạo ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Thực hiện bởi: Nguyễn Thị Thảo Nguyên - MSSV: 051308003361")