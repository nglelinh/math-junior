---
layout: thtt_article
title: "Câu lạc bộ: Giải đáp Tháp nhiều tầng — Vài phút thư giãn — Pascal — Sai lầm ở đâu? — Lo lắng!"
slug: "11-cau-lac-bo"
section: "Câu lạc bộ"
author: "Vũ Đô Quan, VKT, Bính Nam Hà, Ngọc Hiển, Lê Tiến Hùng"
issue: 311
month: "05"
year: 2003
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/311/11-cau-lac-bo/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/photos/banner-clb.webp' | relative_url }}" alt="Chuyên mục Câu lạc bộ">
</figure>

## Giải đáp: Tháp nhiều tầng

Rất vui vì các bạn xây được rất nhiều tháp cao tầng về các khái niệm toán học. Đa số các bạn xây được 30 tầng. Năm bạn xây được cao hơn và cao nhất là: Phạm Quang Huy (8B2, THCS Đà Nẵng, Ngô Quyền, Hải Phòng); Ngô Hải Long (9C, THCS Quỳnh Thọ, Quỳnh Phụ, Thái Bình); Lê Bá Lâm (10A1, THPT Lê Văn Hưu, Thiệu Hóa, Thanh Hóa); Trần Kim Thịnh (7A5, THCS Chu Văn An, TP. Thái Nguyên); Trần Tiến Dũng (9A, THCS Nguyễn Hiền, Nam Hồng, Nam Trực, Nam Định) được nhận quà của tòa soạn.

Sau đây là tháp của bạn Phạm Quang Huy (in từ tầng cao đến tầng thấp liên tiếp nhau):

*O, Tử, Mẫu, Hệ số, Tổ hợp, Hoán vị, Lũy thừa, Chỉnh hợp, Hình thang, Đối xứng tâm, Đối xứng trục, Hình bình hành, Giá trị lớn nhất, Diện tích đa giác, Tam giác vuông cân, Toán bậc nhất một ẩn, Phương trình bậc cao, Hai tam giác đồng dạng, Tỉ số của hai đoạn thẳng, Phương trình có hệ số chữ, Chùm đường thẳng đồng quy, Các hằng đẳng thức đáng nhớ, Số thập phân vô hạn tuần hoàn, Tính chất cơ bản của phân thức, Tính chất đường phân giác của tam giác, Các tỉ số lượng giác của góc nhọn, Hai bất phương trình tương đương, Hệ thức lượng trong tam giác vuông, Ảnh của hình trong phép đối xứng tâm, Quy đồng mẫu thức của nhiều phân thức, Tính chất các góc trong một tam giác, Phương trình chứa dấu giá trị tuyệt đối, Các trường hợp đồng dạng của hai tam giác, Các hằng bất đẳng thức để giải toán cực trị, Phương pháp phân tích đa thức thành nhân tử, Tỉ số các đường cao của hai tam giác đồng dạng, Tổng các bình phương của hai cạnh của tam giác, Các trường hợp đồng dạng của hai tam giác vuông, Phương trình và bất phương trình bậc nhất một ẩn, Hệ thức giữa các cạnh và các góc của tam giác vuông, Các phép tính và biến đổi đồng nhất phân thức đại số, Bất phương trình chứa ẩn trong dấu giá trị tuyệt đối, Toán cực đại toán cực tiểu và chứng minh bất đẳng thức, Tính các đại lượng hình học bằng cách lập phương trình, Bất phương trình một ẩn và bất phương trình tương đương, Quỹ tích các điểm cách một đường thẳng một đoạn cho trước, Biểu diễn tập hợp nghiệm của bất phương trình trên trục số, Phương trình có giá trị tuyệt đối và biện luận phương trình, Vẽ đường thẳng song song để tạo thành các cặp đoạn thẳng tỉ lệ, Mặt cầu tiếp xúc với các đường thẳng chứa cạnh của khối tứ diện, Phương trình bậc nhất một ẩn và các phương trình quy về bậc nhất, Sử dụng công thức diện tích để lập quan hệ về độ dài các đoạn thẳng.*

*VŨ ĐÔ QUAN*

## Giải đáp: Vài phút thư giãn

$$\begin{array}{r}
\text{FOUR} \\
+\;\text{FIVE} \\ \hline
\text{NINE}
\end{array}$$

- Hàng đơn vị: $R + E = E \implies R = 0 \implies O \ne 0$.
- Hàng trăm: $O + I + 1 = 10 + I \implies O = 9$.
- Khi đó: Hàng chục $U + V = 10 + N$; Hàng nghìn $F + F + 1 = N$.

a) Nếu $F = 1$ ta có $N = 3$, suy ra $U + V = 13$. Có $4$ cách chọn $(U, V)$ là $(6, 7), (7, 6), (5, 8), (8, 5)$. Như vậy có $A_4^2 = 12$ cách chọn $(I, E)$ từ $4$ chữ số còn lại sau khi chọn $(U, V)$. Trường hợp này có $4 \times 12 = 48$ đáp án.

b) Nếu $F = 2$ ta có $N = 5$, suy ra $U + V = 15$. Có $2$ cách chọn $(U, V)$ là $(7, 8), (8, 7)$ và $12$ cách chọn $(I, E)$ từ $4$ chữ số còn lại. Trường hợp này có $2 \times 12 = 24$ đáp án.

c) Nếu $F \ge 3$ ta có $N \ge 7$ và suy ra $U + V \ge 17$, vô nghiệm.

Tóm lại có $48 + 24 = 72$ đáp án. Hai bạn Bùi Phương Thảo (10A1, THPT Nguyễn Tất Thành, Cầu Giấy, Hà Nội) và Võ Quang Đảm (12A2, THPT Nguyễn Huệ, TX. Tuy Hòa, Phú Yên) được nhận phần thưởng của THTT.

*VKT*

## Pascal

Bạn biết những gì quanh cái tên nổi tiếng này? Hãy gửi ngay bài viết của bạn về tòa soạn, trong phạm vi một trang A4 thôi nhé.

*BÍNH NAM HÀ*

## Sai lầm ở đâu? — Kết quả: Một lời giải lạ lùng

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/311/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

Lời giải bài toán cho thấy không có số nào thỏa mãn điều kiện đề bài. Chữ số hàng đơn vị hơn chữ số hàng chục $4$ đơn vị, nên khi đảo ngược thứ tự các chữ số của số đó thì hiệu giữa số mới và số cũ phải là $36$, nhưng bài ra lại cho hiệu giữa hai số này là $27$. Từ đó dẫn tới phương trình $0y = 9$, phương trình này vô nghiệm $y$; dẫn đến đẳng thức sai $4 = 3$ (!) vì đã thay đổi yêu cầu của bài toán.

*Nhận xét:* Có nhiều bạn cho rằng đề ra sai và đề nghị sửa lại đề toán. Xin thưa: đề bài không có vấn đề gì đâu! Bài ra yêu cầu tìm số, vậy số đó có thể tồn tại, có thể không. Các bạn có lời bình tốt hơn cả: Thái Đoàn Minh Tuấn (Thái Nguyên), Trần Anh Tuấn (Hà Nội), Nguyễn Văn Định (Nam Định), Ngô Hải Long (Thái Bình), Nguyễn Ngọc Sơn (Phú Yên).

*NGỌC HIỂN*

## Lo lắng!

Trong kì thi học sinh giỏi toán tỉnh Lâm Đồng năm học 2001–2002 có bài toán:

*Cho $(a^2 + b^2)^3 = (a^3 + b^3)^2$ và $ab \ne 0$. Tính giá trị của biểu thức $\dfrac{a}{b} + \dfrac{b}{a}$.*

**Lời giải:** Từ giả thiết ta có:
$$a^6 + 3a^2b^2(a^2 + b^2) + b^6 = a^6 + 2a^3b^3 + b^6$$
$$\iff 3a^2b^2(a^2 + b^2) = 2a^3b^3 \iff \frac{a}{b} + \frac{b}{a} = \frac{2}{3} \quad (\text{vì } ab \ne 0).$$

Giải xong tôi cảm thấy thực sự lo lắng! Các bạn có ý kiến gì cho bài toán này?

*LÊ TIẾN HÙNG (GV THCS TT Madagoui, Đạ Huoai, Lâm Đồng)*
