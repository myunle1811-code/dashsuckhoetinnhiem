import streamlit as st

# Thêm CSS đổi màu nền thành xanh đen
st.markdown(
    """
    <style>
        body, .stApp {
            background-color: #0a192f !important;
            color: #f8fafc !important;
        }
        .block-container {
            background-color: #0a192f !important;
            color: #f8fafc !important;
        }
        .css-18e3th9, .css-1d391kg, .css-1dp5vir, .css-1v0mbdj, .css-1cpxqw2 {
            background-color: #0a192f !important;
            color: #f8fafc !important;
        }
        .stMarkdown, .stHeader, .stText, .stTitle, .stSubtitle, .stDataFrame, .stTable, .stExpander, .stButton, .stSidebar, .stSidebarContent {
            background-color: transparent !important;
            color: #f8fafc !important;
        }
        h1, h2, h3, h4, h5, h6, p, li, span, div {
            color: #f8fafc !important;
        }
        /* Đổi màu chữ sidebar */
        .css-1v0mbdj, .css-1cpxqw2, .css-1d391kg, .css-18e3th9 {
            color: #f8fafc !important;
        }
        /* Đổi màu placeholder input nếu có */
        ::placeholder {
            color: #cbd5e1 !important;
        }
    </style>
    """,
    unsafe_allow_html=True
)
# ===============================
# TITLE + TỔNG QUAN ĐỀ TÀI
# ===============================
st.markdown(
    """
    <style>
        .tongquan-title {
            text-align: center;
            margin-bottom: 0.4rem;
            margin-top: 0.5rem;
            letter-spacing: 2px;
            font-size: 34px;
            font-weight: 700;
            text-transform: uppercase;   /* IN HOA */
        }

        .detai-subtitle {
            text-align: center;
            font-size: 18px;
            font-weight: 500;
            color: #94a3b8;
            margin-bottom: 1.4rem;
            line-height: 1.6;
        }

        hr, .stHorizontalRule {
            margin-top: 1.2rem !important;
        }
    </style>

    <h1 class="tongquan-title">Tổng quan đề tài</h1>
    <div class="detai-subtitle">
        Ứng dụng học máy trong phân loại sức khỏe tài chính<br/>
        và đánh giá tín nhiệm doanh nghiệp
    </div>
    """,
    unsafe_allow_html=True
)

st.write("---")


# ===============================
# SECTION 1
# ===============================
st.header("1. Giới thiệu đề tài")


# ===============================
# SECTION 1
# ===============================

st.markdown("""
Trong bối cảnh thị trường tài chính Việt Nam ngày càng phát triển và mức độ cạnh tranh giữa
các doanh nghiệp ngày càng gia tăng, việc đánh giá sức khỏe tài chính của doanh nghiệp phi tài chính
đóng vai trò quan trọng đối với nhà đầu tư, tổ chức tín dụng và các chủ thể quản lý rủi ro.

Các mô hình xếp hạng tín nhiệm truyền thống thường dựa trên hệ thống tiêu chí cố định kết hợp với
đánh giá định tính của chuyên gia, do đó tồn tại hạn chế về tính chủ quan và khả năng phản ánh đầy đủ
sự đa dạng trong cấu trúc tài chính của doanh nghiệp. Trong khi đó, sự phát triển của các phương pháp
học máy (Machine Learning) cho phép khai thác dữ liệu tài chính ở mức độ sâu hơn, thông qua việc
nhận diện các mẫu hình và mối quan hệ tiềm ẩn trong dữ liệu.

Xuất phát từ thực tiễn đó, đề tài hướng đến việc xây dựng một khung phân tích định lượng ứng dụng
các thuật toán học máy không giám sát nhằm đánh giá sức khỏe tài chính của doanh nghiệp phi tài chính
tại Việt Nam. Trên cơ sở dữ liệu báo cáo tài chính, các chỉ tiêu tài chính được chuẩn hóa và đưa vào
mô hình phân cụm để nhóm các doanh nghiệp có đặc điểm tài chính tương đồng.

Kết quả phân cụm từ mô hình học máy được diễn giải dưới góc độ kinh tế – tài chính, từ đó làm cơ sở
quy đổi sang các mức tín nhiệm tương đối. Cách tiếp cận này giúp nâng cao tính khách quan, khả năng
mở rộng và tính thích ứng của mô hình theo thời gian cũng như theo từng nhóm ngành, phục vụ cho
phân tích đầu tư và công tác quản trị rủi ro.
""")


# ===============================
# SECTION 2
# ===============================
st.header("2. Dữ liệu và chỉ tiêu tài chính")

st.markdown("""
Dữ liệu nghiên cứu được tổng hợp từ báo cáo tài chính năm của doanh nghiệp, bao gồm các nhóm chỉ tiêu chính:
""")

st.markdown("""
- **Khả năng sinh lời**: ROA, ROE, biên lợi nhuận, EBIT trên tổng tài sản  
- **Cơ cấu vốn**: Nợ trên tổng tài sản, nợ trên vốn chủ sở hữu, tỷ lệ vốn chủ sở hữu  
- **Khả năng thanh khoản**: Current Ratio, Cash Ratio, khả năng thanh toán lãi vay  
- **Hiệu quả hoạt động**: Vòng quay tổng tài sản, vòng quay phải thu  
- **Dòng tiền và tăng trưởng**: Dòng tiền trên doanh thu, tăng trưởng doanh thu, lợi nhuận và tài sản  

Toàn bộ biến số được chuẩn hóa nhằm đảm bảo khả năng so sánh giữa các doanh nghiệp có quy mô khác nhau.
""")

# ===============================
# SECTION 3
# ===============================
st.header("3. Phương pháp phân cụm K-Means")

st.markdown("""
Thuật toán K-Means được sử dụng để phân chia doanh nghiệp thành các nhóm dựa trên mức độ tương đồng
của các chỉ tiêu tài chính. Thuật toán tối ưu bằng cách cực tiểu hóa khoảng cách nội cụm,
giúp các doanh nghiệp trong cùng một nhóm có cấu trúc tài chính gần nhau hơn.

Sau quá trình thử nghiệm nhiều cấu hình khác nhau, mô hình được lựa chọn với **6 cụm**,
đảm bảo cân bằng giữa tính ổn định thống kê và khả năng diễn giải kinh tế.
""")

# ===============================
# SECTION 4 & 5
# ===============================

st.markdown("""
### 4. Diễn giải kết quả phân cụm doanh nghiệp

Kết quả phân cụm bằng phương pháp KMeans cho thấy dữ liệu doanh nghiệp được chia thành **6 cụm**
với các đặc điểm tài chính khác nhau. Mỗi cụm đại diện cho một nhóm doanh nghiệp có mức độ sinh lời,
cơ cấu vốn, khả năng thanh toán và rủi ro tài chính tương đối đồng nhất trong nội bộ cụm.

Việc diễn giải các cụm được thực hiện dựa trên giá trị trung bình của các chỉ tiêu tài chính chính,
nhằm làm rõ sự khác biệt tương đối giữa các nhóm doanh nghiệp trong mẫu nghiên cứu.
Các cụm được sắp xếp theo **thứ bậc tài chính tương đối** để làm cơ sở cho bước quy đổi tiếp theo.

---

### 5. Quy đổi cụm sang sức khỏe tài chính và tín nhiệm doanh nghiệp

#### 5.1 Quy đổi cụm sang nhóm sức khỏe tài chính

Trên cơ sở đặc điểm tài chính của từng cụm, nghiên cứu tiến hành **quy đổi các cụm doanh nghiệp
sang bốn nhóm sức khỏe tài chính tổng quát** gồm: *Tốt, Khá, Trung bình và Yếu*.
Việc quy đổi mang tính so sánh tương đối trong cùng mẫu nghiên cứu, phản ánh mức độ sinh lời,
mức độ an toàn tài chính và khả năng thanh toán của doanh nghiệp.

- **Sức khỏe tài chính Tốt**: Sinh lời cao, cơ cấu vốn an toàn, thanh khoản tốt, rủi ro tài chính thấp.
- **Sức khỏe tài chính Khá**: Tình hình tài chính tương đối ổn định, sinh lời khá nhưng vẫn tồn tại rủi ro nhất định.
- **Sức khỏe tài chính Trung bình**: Hiệu quả hoạt động và sinh lời ở mức trung bình, mức độ an toàn tài chính chấp nhận được.
- **Sức khỏe tài chính Yếu**: Sinh lời thấp, đòn bẩy tài chính cao, khả năng thanh toán kém và rủi ro tài chính lớn.

#### 5.2 Quy đổi nhóm sức khỏe tài chính sang tín nhiệm doanh nghiệp
Sau khi xác định nhóm sức khỏe tài chính của từng cụm, nghiên cứu tiếp tục **quy đổi trực tiếp
từng cụm doanh nghiệp sang các mức tín nhiệm từ AAA đến B** nhằm phản ánh mức độ rủi ro tài chính
tương đối giữa các cụm trong cùng mẫu nghiên cứu. Việc gán nhãn tín nhiệm mang tính **so sánh nội bộ**,
không nhằm thay thế các hệ thống xếp hạng tín nhiệm chính thức.

- **Cụm 2 → AAA**: Doanh nghiệp có nền tảng tài chính rất vững, rủi ro tài chính thấp.
- **Cụm 1 → AA**: Doanh nghiệp có tình hình tài chính tốt, hoạt động ổn định và rủi ro thấp.
- **Cụm 5 → A**: Doanh nghiệp có sinh lời khá nhưng đòn bẩy cao hơn, rủi ro ở mức trung bình.
- **Cụm 0 → BBB**: Doanh nghiệp có khả năng tài chính ở mức chấp nhận được nhưng chưa thực sự nổi bật.
- **Cụm 3 → BB**: Doanh nghiệp có rủi ro tài chính cao, hiệu quả hoạt động và thanh khoản hạn chế.
- **Cụm 4 → B**: Doanh nghiệp có sức khỏe tài chính yếu, rủi ro rất cao và khả năng chống chịu thấp.

Cách tiếp cận này giúp nhà đầu tư nhanh chóng nhận diện mức độ rủi ro tài chính của doanh nghiệp
thông qua nhãn sức khỏe và tín nhiệm tổng hợp, hỗ trợ quá trình sàng lọc cổ phiếu
và ra quyết định đầu tư phù hợp với khẩu vị rủi ro.
""")


# ===============================
# FOOTER
# ===============================
st.write("---")
st.markdown(
    """
<center>
<span style='font-size:14px;color:#6b7280;'>
Trang Home cung cấp tổng quan dữ liệu, phương pháp và logic phân tích của hệ thống đánh giá sức khỏe tài chính doanh nghiệp.
</span>
</center>
""",
    unsafe_allow_html=True
)
