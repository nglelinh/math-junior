---
layout: thtt_article
title: "Du lịch thế giới qua các bài toán hay"
slug: 14-du-lich-the-gioi-qua-cac-bai-toan-hay
section: "Du lịch thế giới qua các bài toán hay"
author: "Trần Hữu Nam, Hồ Hải (Hà Nội)"
issue: 484
month: "10"
year: 2017
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/484/14-du-lich-the-gioi-qua-cac-bai-toan-hay/
---

Tạp chí TH&TT số 484 giới thiệu hai bài toán chọn lọc từ kỳ thi Putnam 2010 và Olympic Toán Canada 2015 cùng lời giải.

### Bài 7 (Putnam Mathematical Competition, 2010)
Tồn tại hay không dãy vô hạn các số thực $a_1, a_2, a_3, \dots$ sao cho $a_1^m + a_2^m + a_3^m + \dots = m$ với mọi số nguyên dương $m$?

**Lời giải.**
*Cách 1.* Không tồn tại. Nếu có, theo BĐT Bunyakovsky:
$$8 = (a_1^2 + a_2^2 + \dots)(a_1^4 + a_2^4 + \dots) \ge (a_1^3 + a_2^3 + \dots)^2 = 9, \quad \text{vô lý.}$$

*Cách 2.* Nếu $a_k^2 \in [0; 1]$ với mọi $k$ thì $a_k^4 \le a_k^2 \Rightarrow 4 = \sum a_k^4 \le \sum a_k^2 = 2$, vô lý. Suy ra tồn tại $k$ để $a_k^2 > 1$; khi $m$ đủ lớn thì $a_k^{2m} > 2m \Rightarrow \sum a_i^{2m} > 2m$, mâu thuẫn.

*Cách 3.* Từ $\sum_{k=1}^\infty a_k^2 = 2$ suy ra $a_k^2 \le 2$ nên $a_k^4 \le 2a_k^2$ (dấu bằng khi $a_k^2 \in \{0; 2\}$). Để $\sum a_k^4 = 4$, phải có đúng một chỉ số $k$ với $a_k^2 = 2$ và mọi số hạng khác bằng $0$. Khi đó $\sum a_k^{2m} = 2^m \neq 2m$ với mọi $m > 2$, mâu thuẫn.

### Bài 8 (Canada MO, 2015)
Cho $\triangle ABC$ nhọn có $D, E, F$ là hình chiếu vuông góc của $A, B, C$ trên $BC, CA, AB$ và $H$ là trực tâm. Chứng minh:
$$\frac{AB \cdot BC + BC \cdot CA + CA \cdot AB}{AH \cdot AD + BH \cdot BE + CH \cdot CF} \le 2 \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/484/figures/hinh-40-du-lich-bai-8.svg' | relative_url }}" alt="Hình minh họa Bài 8 (Canada MO 2015): Tam giác ABC nhọn và trực tâm H">
  <figcaption>Hình minh họa Bài 8 (Canada MO, 2015)</figcaption>
</figure>

**Lời giải.** Kí hiệu $BC = a, CA = b, AB = c$.

*Cách 1.* Từ $AH \cdot AD = AF \cdot AB = AE \cdot AC$ suy ra $2AH \cdot AD = AF \cdot AB + AE \cdot AC$. Cộng vòng quanh ba đẳng thức tương tự:
$$2(AH \cdot AD + BH \cdot BE + CH \cdot CF) = AB(AF + BF) + AC(AE + CE) + BC(CD + BD) = a^2 + b^2 + c^2.$$
BĐT $(1)$ trở thành $\dfrac{ab + bc + ca}{\frac{a^2 + b^2 + c^2}{2}} \le 2 \Leftrightarrow \dfrac{1}{2}[(a - b)^2 + (b - c)^2 + (c - a)^2] \ge 0$ (luôn đúng). Đẳng thức khi $\triangle ABC$ đều.

*Cách 2.* Do $BFHD$ nội tiếp nên $AH \cdot AD = AF \cdot AB = AB \cdot AC \cos A = bc\cos A$; tương tự $BH \cdot BE = ac\cos B$, $CH \cdot CF = ab\cos C$. Áp dụng định lý côsin thu được $bc\cos A + ca\cos B + ab\cos C = \dfrac{a^2 + b^2 + c^2}{2}$, đưa về chứng minh như Cách 1.

*Cách 3* *(Châu Minh Khánh, 12T1 THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long).*
Từ $\triangle BDH \backsim \triangle BEC$ và $\triangle CDH \backsim \triangle CFB$ có $BH \cdot BE + CH \cdot CF = BC(BD + CD) = a^2$. Tương tự $AH \cdot AD + CH \cdot CF = b^2$, $AH \cdot AD + BH \cdot BE = c^2$. Cộng ba đẳng thức rồi chia 2 thu được $AH \cdot AD + BH \cdot BE + CH \cdot CF = \dfrac{a^2 + b^2 + c^2}{2}$, rồi dùng Cauchy $ab + bc + ca \le a^2 + b^2 + c^2$.

*(Trần Hữu Nam — Hà Nội; nhận xét mở rộng Bài 7 cho dãy số phức hội tụ tuyệt đối.)*

---

## Bài tập đề nghị
*(Hạn gửi lời giải về Tòa soạn trước ngày 30/11/2017 — Hồ Hải, Hà Nội)*

**Bài 11.** Tìm tất cả các cặp số nguyên dương $(x; y)$ sao cho $x^y = y^{x - y}$.

**Bài 12.** Cho 9 điểm nằm trong một hình vuông đơn vị. Chứng minh luôn tồn tại 3 điểm trong số đó là 3 đỉnh của một tam giác có diện tích không lớn hơn $\dfrac{1}{8}$.
