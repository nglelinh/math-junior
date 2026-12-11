---
layout: thtt_article
title: "Trao đổi về bài «Một bất đẳng thức có nhiều ứng dụng»"
slug: "14-ban-doc-tim-toi-trao-doi-ve-bai-mot-bat-dang-thuc-co-nhieu-ung-dung"
section: "Bạn đọc tìm tòi"
author: "Khổng Chí Nguyên & THTT"
issue: 329
month: "11"
year: 2004
magazine_pages: "27"
pages: "27"
lang: vi
permalink: /thtt/329/14-ban-doc-tim-toi-trao-doi-ve-bai-mot-bat-dang-thuc-co-nhieu-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/329/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*(THTT số 328 tháng 10.2004)*

Bất đẳng thức nêu ở Ví dụ 3 không đúng khi $a = b = c > 1$. Nếu áp dụng đúng BĐT (2) trong bài báo nói trên thì mẫu số của phân số ở lời giải chưa đúng. Xin đề xuất BĐT sau coi là Ví dụ 7.

### Ví dụ 7

*Cho $a, b, c$ là các số dương. Chứng minh rằng*

$$\frac{a^2}{b^2 + bc + c^2} + \frac{b^2}{c^2 + ca + a^2} + \frac{c^2}{a^2 + ab + b^2} \ge 1.$$

**Lời giải.** Đặt vế trái của BĐT trên là $T$. Áp dụng BĐT (2) và (3) trong bài báo được

$$\begin{aligned}
T &\ge \frac{(a^2 + b^2 + c^2)^2}{a^2(b^2 + bc + c^2) + b^2(c^2 + ca + a^2) + c^2(a^2 + ab + b^2)} \\
&= \frac{(a^2 + b^2 + c^2)^2}{2(a^2 b^2 + b^2 c^2 + c^2 a^2) + (ab)(bc) + (ca)(ab) + (bc)(ca)} \\
&\ge \frac{a^4 + b^4 + c^4 + 2(a^2 b^2 + b^2 c^2 + c^2 a^2)}{3(a^2 b^2 + b^2 c^2 + c^2 a^2)} \\
&\ge \frac{3(a^2 b^2 + b^2 c^2 + c^2 a^2)}{3(a^2 b^2 + b^2 c^2 + c^2 a^2)} = 1.
\end{aligned}$$

Nếu kết hợp với $1 \ge \frac{ab + bc + ca}{a^2 + b^2 + c^2}$ thì ta được

$$T \ge \frac{ab + bc + ca}{a^2 + b^2 + c^2}.$$

BĐT cuối cùng này cũng có thể chứng minh được bằng cách áp dụng BĐT (1) và (3) trong bài báo trên.

*KHỔNG CHÍ NGUYÊN (Trường CĐSP Tuyên Quang)*

### Lời Tòa soạn

Nhận xét trên là đúng. Trong Ví dụ 3 ở bài báo nói trên đã in thiếu giả thiết là các số dương $a, b, c$ *không lớn hơn $1$*. Lúc đó $a^2 \le a$, $b^2 \le b$, $c^2 \le c$ và lời giải vẫn giữ nguyên.

*Chú ý.* Ở dòng 5 cột trái trang 14, mục Giải bài kì trước trong THTT số 328 (10.2004) xin sửa số $10^{10} = 1024$ thành $2^{10} = 1024$.

Cảm ơn bạn Khổng Chí Nguyên và thành thật xin lỗi bạn đọc cùng tác giả bài báo trên.

**THTT**
