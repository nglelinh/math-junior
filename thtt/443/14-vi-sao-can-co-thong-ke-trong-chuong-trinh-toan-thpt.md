---
layout: thtt_article
title: "Vì sao cần có thống kê trong chương trình toán THPT"
slug: "14-vi-sao-can-co-thong-ke-trong-chuong-trinh-toan-thpt"
section: "Diễn đàn dạy học toán"
author: "Đặng Hùng Thắng (GV Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 443
month: "05"
year: 2014
magazine_pages: "29–31"
pages: "29–31"
lang: vi
permalink: /thtt/443/14-vi-sao-can-co-thong-ke-trong-chuong-trinh-toan-thpt/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/443/photos/header-diendan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

## I. Thống kê là gì?

Thông tin dưới dạng số liệu tràn ngập trong đời sống hàng ngày, nhưng dữ liệu thô chưa phải là thông tin hay tri thức. **Thống kê** là khoa học về các phương pháp và công cụ để:

- Thu thập, tổ chức và trình bày dữ liệu.
- Thiết kế, phân tích và xử lí dữ liệu.
- Rút ra thông tin, tri thức hữu ích từ dữ liệu.
- Ước lượng hiện tại, dự báo tương lai căn cứ trên dữ liệu.

Thống kê luôn đi song hành với lí thuyết xác suất — ngôn ngữ xác suất là nền tảng cho các suy luận thống kê. Dù mang đậm tính toán học, các bài toán cốt lõi của thống kê kết nối nhiều lĩnh vực khác nhau.

## II. Vai trò của thống kê

Trong xã hội hiện đại, mọi chính phủ đều cần cơ quan thống kê dân số, giáo dục, kinh tế để hoạch định chính sách. Trong nghiên cứu khoa học, quy trình kiểm chứng giả thuyết từ thiết kế thí nghiệm, thu thập dữ liệu đến phân tích và diễn giải đều gắn với thống kê. Trong kỉ nguyên dữ liệu lớn (Big Data), thống kê còn tạo ra những đột phá công nghệ — chẳng hạn hệ thống dịch máy tự động của Google được xây dựng dựa trên mô hình thống kê. Thống kê hiện được ứng dụng sâu rộng trong khoa học tự nhiên, kinh tế, nông nghiệp, y học đến khoa học xã hội và nhân văn.

## III. Thống kê trong chương trình môn Toán THPT

Tư duy thống kê là năng lực công dân thiết yếu trong đời sống hiện đại. Từ đầu thế kỉ 20, H. G. Wells (bản in ghi *H. D. Well*) đã dự báo rằng hiểu biết thống kê sẽ trở nên cần thiết như khả năng biết đọc, biết viết. Năm 1973, UNESCO khẳng định Xác suất – Thống kê là một trong 9 quan điểm chủ chốt của học vấn phổ thông hiện đại.

Ở Việt Nam, đến đợt thay sách giáo khoa năm 2006, Xác suất – Thống kê mới xuất hiện với thời lượng rất hạn chế (chương *Thống kê* ở lớp 7, lớp 10 và *Tổ hợp – Xác suất* ở lớp 11), song thực tế ít được chú trọng vì không xuất hiện trong đề thi, trong khi nhiều kĩ thuật biến đổi đại số – giải tích nặng nề lại chiếm phần lớn thời lượng. Tác giả cũng dẫn nhận định của PGS. Văn Như Cương (Báo Giáo dục, 27/10/2013) đề nghị giảm tải những nội dung ít dùng trong đời sống và tăng cường kiến thức thiết thực như Xác suất – Thống kê.

## IV. Một minh hoạ về ứng dụng của thống kê

Một công ty dược phẩm cần thử nghiệm xem thuốc mới điều trị bệnh A có tốt hơn thuốc cũ hay không, tức là xác suất khỏi bệnh $p_1$ (thuốc mới) có lớn hơn $p_2$ (thuốc cũ) hay không. Công ty chia hai nhóm: Nhóm 1 gồm $N_1$ bệnh nhân dùng thuốc mới ($n_1$ khỏi, $m_1$ không khỏi) và Nhóm 2 gồm $N_2$ bệnh nhân dùng thuốc cũ ($n_2$ khỏi, $m_2$ không khỏi):

| | Khỏi | Không khỏi | Tổng |
|---|---|---|---|
| **Nhóm 1** | $n_1$ | $m_1$ | $N_1 = n_1 + m_1$ |
| **Nhóm 2** | $n_2$ | $m_2$ | $N_2 = n_2 + m_2$ |
| **Tổng** | $n = n_1 + n_2$ | $m = m_1 + m_2$ | $N = N_1 + N_2$ |

Tần suất khỏi bệnh của hai nhóm là $f_1 = \dfrac{n_1}{N_1}$ và $f_2 = \dfrac{n_2}{N_2}$. Do biến động ngẫu nhiên của mẫu (giống như tung đồng xu cân đối), việc $f_1 > f_2$ chưa đủ để kết luận $p_1 > p_2$.

Nhà toán học người Anh R. Fisher đã đưa ra **tiêu chuẩn khi-bình phương** ($\chi^2$, bản in ghi kí hiệu $\lambda^2$):

Với mẫu quan sát $\{n_1, m_1, n_2, m_2\}$, đặt

$$T = T(n_1, m_1, n_2, m_2) = N\left(\frac{n_1^2}{nN_1} + \frac{n_2^2}{nN_2} + \frac{m_1^2}{mN_1} + \frac{m_2^2}{mN_2} - 1\right)$$

trong đó $n = n_1 + n_2$, $m = m_1 + m_2$, $N = n + m$, $N_1 = n_1 + m_1$, $N_2 = n_2 + m_2$.

- Nếu $T > 3{,}841$ thì ta khẳng định $p_1 > p_2$ với xác suất sai lầm $0{,}05$.
- Nếu $T > 6{,}635$ thì ta kết luận $p_1 > p_2$ với xác suất sai lầm $0{,}01$.

**Thí dụ 1.** Nhóm 1 có $10$ bệnh nhân dùng thuốc mới ($7$ khỏi, $3$ không khỏi); Nhóm 2 có $20$ bệnh nhân dùng thuốc cũ ($5$ khỏi, $15$ không khỏi):

| | Khỏi | Không khỏi | Tổng |
|---|---|---|---|
| **Nhóm 1** | $n_1 = 7$ | $m_1 = 3$ | $N_1 = 10$ |
| **Nhóm 2** | $n_2 = 5$ | $m_2 = 15$ | $N_2 = 20$ |
| **Tổng** | $n = 12$ | $m = 18$ | $N = 30$ |

Tần suất khỏi bệnh là $f_1 = 0{,}7$ và $f_2 = 0{,}25$. Tính được $T = 5{,}625 > 3{,}841$, nên ta kết luận $p_1 > p_2$ ("thuốc mới tốt hơn thuốc cũ") với xác suất sai lầm $0{,}05$.

**Thí dụ 2.** Nhóm 1 có $20$ bệnh nhân ($14$ khỏi, $6$ không khỏi); Nhóm 2 có $40$ bệnh nhân ($10$ khỏi, $30$ không khỏi):

| | Khỏi | Không khỏi | Tổng |
|---|---|---|---|
| **Nhóm 1** | $n_1 = 14$ | $m_1 = 6$ | $N_1 = 20$ |
| **Nhóm 2** | $n_2 = 10$ | $m_2 = 30$ | $N_2 = 40$ |
| **Tổng** | $n = 24$ | $m = 36$ | $N = 60$ |

Tần suất khỏi bệnh vẫn là $f_1 = 0{,}7$ và $f_2 = 0{,}25$, nhưng với cỡ mẫu lớn hơn ta tính được $T = 11{,}25 > 6{,}635$. Khi đó ta kết luận $p_1 > p_2$ ("thuốc mới tốt hơn thuốc cũ") với xác suất sai lầm chỉ còn $0{,}01$.
