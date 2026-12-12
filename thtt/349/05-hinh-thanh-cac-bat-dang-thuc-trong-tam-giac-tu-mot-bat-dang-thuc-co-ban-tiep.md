---
layout: thtt_article
title: "Hình thành các bất đẳng thức trong tam giác từ một bất đẳng thức cơ bản (Tiếp theo kì trước)"
slug: "05-hinh-thanh-cac-bat-dang-thuc-trong-tam-giac-tu-mot-bat-dang-thuc-co-ban-tiep"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Thái Viết Thảo (Sở GD-ĐT Nghệ An)"
issue: 349
month: "07"
year: 2006
magazine_pages: "9–10"
pages: "9–10"
lang: vi
permalink: /thtt/349/05-hinh-thanh-cac-bat-dang-thuc-trong-tam-giac-tu-mot-bat-dang-thuc-co-ban-tiep/
---

### II. Các bất đẳng thức liên quan đến đường tròn ngoại tiếp

Khi cho điểm $M$ trùng với tâm đường tròn ngoại tiếp tam giác $ABC$, BĐT cơ bản $(*)$ trở thành:

$$R^2(\alpha + \beta + \gamma)^2 \ge a^2 \beta\gamma + b^2 \alpha\gamma + c^2 \alpha\beta \qquad (4^*)$$

Từ $(4^*)$, chọn các bộ $(\alpha, \beta, \gamma)$ thích hợp ta thu được nhiều hệ quả đẹp:

- Chọn $\alpha = \beta = \gamma$:
  $$R^2 \ge \frac{a^2 + b^2 + c^2}{9}.$$
- Chọn $\alpha = a, \ \beta = b, \ \gamma = c$:
  $$R \ge 2r.$$
- Chọn $\alpha = \beta = -\gamma$:
  $$R^2 + a^2 + b^2 \ge c^2.$$
- Chọn $\alpha = bc, \ \beta = ca, \ \gamma = ab$:
  $$(ab + bc + ca)\sqrt{\frac{abc}{a^3 + b^3 + c^3}} \ge 4S \qquad (17).$$
- Chọn $\alpha = b + c, \ \beta = c + a, \ \gamma = a + b$:
  $$8R(R - 2r) \ge (a - b)^2 + (b - c)^2 + (c - a)^2 \qquad (18).$$

Thay $a = 2R\sin A$, $b = 2R\sin B$, $c = 2R\sin C$ vào $(4^*)$ ta có dạng lượng giác:

$$(\alpha + \beta + \gamma)^2 \ge 4(\beta\gamma\sin^2 A + \alpha\gamma\sin^2 B + \alpha\beta\sin^2 C) \qquad (5^*)$$

Từ $(5^*)$ tiếp tục rút ra:
- Chọn $\alpha = c, \ \beta = a, \ \gamma = b$:
  $$p^2 \ge ab\sin^2 A + bc\sin^2 B + ca\sin^2 C \qquad (19).$$
- Chọn $\alpha = \cos A, \ \beta = \cos B, \ \gamma = \cos C$ (chú ý $\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$):
  $$(R + r)^2 \ge a^2 \cos B \cos C + b^2 \cos C \cos A + c^2 \cos A \cos B \qquad (20).$$

### III. Các bất đẳng thức về đường tròn nội tiếp

Áp dụng BĐT $(*)$ khi $M$ trùng với tâm $T$ đường tròn nội tiếp tam giác $ABC$:

$$(\alpha + \beta + \gamma)(\alpha TA^2 + \beta TB^2 + \gamma TC^2) \ge a^2 \beta\gamma + b^2 \alpha\gamma + c^2 \alpha\beta \qquad (6^*)$$

Từ $(6^*)$, chọn các bộ $(\alpha, \beta, \gamma)$ tương ứng:

- Chọn $\alpha = \beta = \gamma$:
  $$TA^2 + TB^2 + TC^2 \ge \frac{a^2 + b^2 + c^2}{3} \qquad (21).$$
- Chọn $\alpha = \dfrac{a}{TA}, \ \beta = \dfrac{b}{TB}, \ \gamma = \dfrac{c}{TC}$:
  $$a\sin\frac{A}{2} + b\sin\frac{B}{2} + c\sin\frac{C}{2} \ge p \qquad (22).$$
- Chọn $\alpha = p - a, \ \beta = p - b, \ \gamma = p - c$:
  $$\frac{TA^2}{r_a} + \frac{TB^2}{r_b} + \frac{TC^2}{r_c} \ge 8(R - r) \Leftrightarrow \frac{1}{r_a^3} + \frac{1}{r_b^3} + \frac{1}{r_c^3} \ge \frac{8R - 9r}{S^2} \qquad (23).$$
- Chọn $\alpha = \sin\dfrac{A}{2}, \ \beta = \sin\dfrac{B}{2}, \ \gamma = \sin\dfrac{C}{2}$:
  $$\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)\left(\frac{1}{\sin\frac{A}{2}} + \frac{1}{\sin\frac{B}{2}} + \frac{1}{\sin\frac{C}{2}}\right) \ge \frac{1}{r}\left(a\cos\frac{A}{2} + b\cos\frac{B}{2} + c\cos\frac{C}{2}\right) \qquad (24).$$

### Bài tập tự giải

Chỉ qua năm vị trí đặc biệt của điểm $M$ ta đã thu được 24 bất đẳng thức. Bạn đọc tự chứng minh thêm các bất đẳng thức sau bằng cùng phương pháp:

**Bài 1.** Chứng minh trong mọi tam giác $ABC$: $r_a^2 + r_b^2 + r_c^2 \ge 6r^2 + 24Rr - p^2$, trong đó $r_a, r_b, r_c$ là các bán kính đường tròn bàng tiếp các góc $A, B, C$.

**Bài 2.** Cho điểm $P$ tùy ý trong tam giác $ABC$, hình chiếu lên $BC, CA, AB$ là $A_1, B_1, C_1$. Đặt $PA = d_1, PB = d_2, PC = d_3$ và $PA_1 = r_1, PB_1 = r_2, PC_1 = r_3$. Chứng minh rằng:
- a) $3(r_1^2 + r_2^2 + r_3^2) \ge d_1^2 \sin^2 A + d_2^2 \sin^2 B + d_3^2 \sin^2 C$;
- b) $(a^2 + b^2 + c^2)(S_a^2 + S_b^2 + S_c^2) \ge S^2(R_1^2 + R_2^2 + R_3^2)$;
- c) $\sqrt{IA^2 + IB^2 + IC^2} \le \dfrac{a^2 + b^2 + c^2}{a + b + c}$ (với $I$ là tâm nội tiếp $\triangle ABC$; $S, S_a, S_b, S_c$ lần lượt là diện tích $\triangle ABC, \triangle PBC, \triangle PCA, \triangle PAB$).

**Bài 3.** Với điểm $M$ bất kì và các số thực tùy ý $\alpha, \beta, \gamma$, chứng minh rằng:

$$(\alpha + \beta + \gamma)(\alpha MB^2 \cdot MC^2 + \beta MC^2 \cdot MA^2 + \gamma MA^2 \cdot MB^2) \ge a^2 MA^2 \beta\gamma + b^2 MB^2 \alpha\gamma + c^2 MC^2 \alpha\beta.$$
