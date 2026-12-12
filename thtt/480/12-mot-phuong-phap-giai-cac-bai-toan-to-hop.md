---
layout: thtt_article
title: "Một phương pháp giải các bài toán tổ hợp"
slug: 12-mot-phuong-phap-giai-cac-bai-toan-to-hop
section: "Bạn đọc tìm tòi"
author: "Vũ Đình Hòa (GV Khoa Toán - Tin, ĐHSP Hà Nội)"
issue: 480
month: "06"
year: 2017
magazine_pages: "28"
pages: [30]
lang: vi
permalink: /thtt/480/12-mot-phuong-phap-giai-cac-bai-toan-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Bài viết này tôi muốn trao đổi với các bạn trẻ yêu toán một cách tiếp cận giải bài toán tổ hợp. Thông thường, một bài toán tổ hợp khó là bài toán mà chúng ta không tìm được yếu tố toán học để giải nó. Một trong các bài toán đó là bài số 4 của kỳ thi học sinh giỏi Toán Quốc gia năm 2016. Bài toán này được dư luận chung đánh giá là một bài toán hay, từ một điều kiện cho trước rất lỏng lẻo suy ra được một tính chất chặt chẽ của hình chữ nhật. Bài toán này là một bài toán khó, vì các bạn đều không biết bấu bíu vào đâu để giải bài toán này. Kinh nghiệm là trong các trường hợp này, chúng ta phải mổ xẻ nó để tìm ra đặc trưng của bài toán. Yếu tố toán học trong bài toán này chính là sự khác loại của cây trồng tại một ô với số đông các cây chiếm ưu thế trong dòng hoặc trong cột chứa nó. Sau đây xin giới thiệu với các bạn lời giải của bài toán.

**BÀI TOÁN** *(Bài số 4 kỳ thi chọn học sinh giỏi Toán Quốc gia năm 2016).* *Người ta trồng hai loại cây khác nhau trên một miếng đất hình chữ nhật kích thước $m \times n$ ô vuông (mỗi ô trồng một cây). Một cách trồng cây được gọi là ấn tượng nếu như:*

*i) Số lượng cây được trồng của hai loại cây bằng nhau;*

*ii) Số lượng chênh lệch của hai loại cây trên mỗi hàng không nhỏ hơn một nửa số ô của hàng đó và số lượng chênh lệch của hai loại cây trên mỗi cột không nhỏ hơn một nửa số ô của cột đó.*

*a) Hãy chỉ ra một cách trồng cây ấn tượng khi $m = n = 2016$.*

*b) Chứng minh nếu có một cách trồng cây ấn tượng thì cả $m$ và $n$ đều là bội của $4$.*

**Lời giải.** Ta thay một loại cây là số $+1$ và loại kia là $-1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/480/figures/hinh-27-ban-doc-tim-toi-grid.svg' | relative_url }}" alt="Bảng 4x4 ô vuông trồng cây ấn tượng">
</figure>

**a)** Vì số $2016$ là số khá lớn, cho nên rõ ràng chúng ta phải xét hình chữ nhật có kích thước nhỏ hơn có thể trồng ấn tượng được. Câu b) của bài toán gợi ý rằng có thể trồng cây ấn tượng trong hình vuông $4 \times 4$. Có hai cách sử dụng hình vuông này. Hoặc là ta chia hình vuông $2016 \times 2016$ thành các hình vuông $4 \times 4$, hoặc là ta xét hình vuông $4 \times 4$ hình vuông, mỗi hình vuông nhỏ có kích thước $504 \times 504$ ô vuông. Bảng $4 \times 4$ ô vuông có một cách trồng ấn tượng như hình bên. Từ bảng hình vuông này, ta ghép lại thành bảng $2016 \times 2016$ ô vuông có cách trồng cây ấn tượng. Hoặc ta coi mỗi ô là một hình vuông lớn kích thước $504 \times 504$ ô vuông và trồng trong hình vuông ứng với $+1$ (hoặc $-1$) toàn bộ $504 \times 504$ cây loại $+1$ (hoặc toàn bộ là $-1$). Và hai cách này là hai cách trồng cây thỏa mãn yêu cầu đầu bài.

**b)** Để chứng minh b), ta chứng minh rằng khi có cách trồng cây ấn tượng thì ii) đều phải trở thành đẳng thức cho mọi hàng và cột.

Ký hiệu $m^+$ số hàng mà số cây $+1$ nhiều hơn cây $-1$.

Ký hiệu $m^-$ số hàng mà số cây $-1$ nhiều hơn cây $+1$.

Ký hiệu $m_0 = \min(m^+, m^-)$.

Ký hiệu $n^+$ số cột mà số cây $+1$ nhiều hơn cây $-1$.

Ký hiệu $n^-$ số cột mà số cây $-1$ nhiều hơn cây $+1$.

Ký hiệu $n_0 = \min(n^+, n^-)$.

Ta ký hiệu $S$ là số các cây gọi là *xấu* (là cây trái loại với loại cây chiếm đa số trên dòng hoặc trên cột chứa nó – đây chính là tính chất toán học cho ta lời giải bài toán). Mỗi cây trên dòng $+1$ (dòng nhiều $+1$ hơn $-1$) cắt cột $-1$ (cột có nhiều $-1$ hơn là $+1$) là một cây xấu (theo cột hoặc theo dòng) nên ta có $S \ge m^+ \times n^- + m^- \times n^+$. Thay $m^+, m^-$ bởi $m_0$, ta có $S \ge m_0 \cdot n$. Tương tự $S \ge n_0 \cdot m$, cho nên:

$$2S \ge m_0 n + n_0 m \Leftrightarrow S \ge \frac{1}{2}(m_0 n + n_0 m) \quad (*)$$

Mặt khác, áp dụng giả thiết, số cây $-1$ trên $m^+$ dòng $+1$ không nhiều hơn $\dfrac{1}{4}nm^+$, và số cây $+1$ trên các dòng $-1$ không vượt quá $\dfrac{1}{2}mn - \dfrac{3}{4}nm^+$, cho nên tổng số cây xấu theo dòng không vượt quá:

$$\frac{1}{4}nm^+ + \frac{1}{2}mn - \frac{3}{4}nm^+ = \frac{1}{2}m^- n.$$

Tương tự, số cây xấu theo dòng không vượt quá $\dfrac{1}{2}m^+ n$, cho nên số cây xấu theo dòng không vượt quá $\dfrac{1}{2}m_0 n$. Tương tự, số cây xấu theo cột không vượt quá $\dfrac{1}{2}n_0 m$. Vậy suy ra $S \le \dfrac{1}{2}n_0 m + \dfrac{1}{2}m_0 n$.

Từ $(*)$ suy ra phải có đẳng thức tại mỗi bất đẳng thức. Từ các đẳng thức này, dễ dàng suy ra $m, n$ đều là bội của $4$ (đpcm).
