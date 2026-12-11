---
layout: thtt_article
title: "Hình thành các bất đẳng thức trong tam giác từ một bất đẳng thức cơ bản"
slug: "06-hinh-thanh-cac-bat-dang-thuc-trong-tam-giac"
section: "Tìm hiểu sâu thêm Toán học sơ cấp"
author: "Thái Viết Thảo (Sở GD–ĐT Nghệ An)"
issue: 348
month: "06"
year: 2006
magazine_pages: "11–12, tiếp tr. 28"
pages: "11–12, 28"
lang: vi
permalink: /thtt/348/06-hinh-thanh-cac-bat-dang-thuc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học sơ cấp">
</figure>

Cho $\triangle ABC$ có $BC = a, CA = b, AB = c$, diện tích $S$, bán kính nội tiếp $r$, ngoại tiếp $R$, các đường trung tuyến $m_a, m_b, m_c$. Với điểm $M$ bất kì và ba số thực $\alpha, \beta, \gamma$, xuất phát từ $(\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC})^2 \ge 0$ và đồng nhất thức $2\overrightarrow{MA}\cdot\overrightarrow{MB} = MA^2 + MB^2 - AB^2$, ta thu được bất đẳng thức cơ bản:

$$(\alpha + \beta + \gamma)(\alpha MA^2 + \beta MB^2 + \gamma MC^2) \ge a^2\beta\gamma + b^2\gamma\alpha + c^2\alpha\beta. \qquad (*)$$

Đẳng thức xảy ra khi và chỉ khi $\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \overrightarrow{0}$.

## I. Các bất đẳng thức liên quan đến đường trung tuyến

### a) Chọn $M$ là trọng tâm $G$ của $\triangle ABC$
Khi đó $MA = \dfrac{2}{3}m_a$, nên $(*)$ trở thành:

$$(\alpha + \beta + \gamma)(\alpha m_a^2 + \beta m_b^2 + \gamma m_c^2) \ge \frac{9}{4}(a^2\beta\gamma + b^2\gamma\alpha + c^2\alpha\beta). \qquad (1^*)$$

- Chọn $\alpha = a, \beta = b, \gamma = c$:
  $$a m_a^2 + b m_b^2 + c m_c^2 \ge \frac{9}{4}abc, \qquad (1)$$
  tương đương với $\dfrac{m_a^2}{h_a} + \dfrac{m_b^2}{h_b} + \dfrac{m_c^2}{h_c} \ge \dfrac{9}{2}R$ và $3(a^3 + b^3 + c^3) + 9abc \le 2(a + b + c)(a^2 + b^2 + c^2)$.
- Chọn $\alpha = p - a, \beta = p - b, \gamma = p - c$ (với $p = \dfrac{a+b+c}{2}$) và dùng $\dfrac{1}{p-a} + \dfrac{1}{p-b} + \dfrac{1}{p-c} = \dfrac{4R + r}{pr}$:
  $$(p - a)m_a^2 + (p - b)m_b^2 + (p - c)m_c^2 \ge 9S(R - r).$$
- Chọn $\alpha = \dfrac{a}{m_a}, \beta = \dfrac{b}{m_b}, \gamma = \dfrac{c}{m_c}$:
  $$a m_b m_c + b m_c m_a + c m_a m_b \ge \frac{9}{4}abc. \qquad (3)$$
- Chọn $\alpha = bc, \beta = ca, \gamma = ab$:
  $$\frac{m_a^2}{a} + \frac{m_b^2}{b} + \frac{m_c^2}{c} \ge \frac{9}{4}\cdot\frac{a^3 + b^3 + c^3}{ab + bc + ca}. \qquad (4)$$

### b) Dựng tam giác trung tuyến $AKH$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/348/figures/bdt-tam-giac-hinh-1.svg' | relative_url }}" alt="Tam giác ABC với ba trung tuyến AK, BN, CP và hình bình hành APCH">
  <figcaption>Hình vẽ dựng tam giác trung tuyến AKH</figcaption>
</figure>

Gọi $AK, BN, CP$ là ba trung tuyến, dựng hình bình hành $APCH$. Khi đó $AK = m_a, KH = m_b, HA = m_c$ và $NH = \dfrac{a}{2}, NA = \dfrac{b}{2}, NK = \dfrac{c}{2}$. Áp dụng $(*)$ cho $\triangle AKH$ với điểm $N$:

$$(\alpha + \beta + \gamma)(\alpha a^2 + \beta b^2 + \gamma c^2) \ge 4(m_a^2\beta\gamma + m_b^2\gamma\alpha + m_c^2\alpha\beta). \qquad (2^*)$$

Từ $(2^*)$ lần lượt chọn các bộ $(\alpha, \beta, \gamma)$:
- $\alpha = m_a, \beta = m_b, \gamma = m_c$: $a^2 m_a + b^2 m_b + c^2 m_c \ge 4m_a m_b m_c$ $(5)$.
- $\alpha = \dfrac{m_a}{a}, \beta = \dfrac{m_b}{b}, \gamma = \dfrac{m_c}{c}$: $bc m_a + ac m_b + ab m_c \ge 4m_a m_b m_c$ $(6)$.
- $\alpha = a^2, \beta = b^2, \gamma = c^2$: $bc m_a + ac m_b + ab m_c \le \dfrac{\sqrt{3}}{2}\sqrt{(a^2+b^2+c^2)(a^4+b^4+c^4)}$ $(7)$.
- Áp dụng BĐT Ptolémée cho các tứ giác $GNAP, GKCN, GPBK$ có $bc m_a + ac m_b + ab m_c \ge a^2 m_a + b^2 m_b + c^2 m_c$ $(8)$, kết hợp $(5), (7), (8)$ thu được chuỗi BĐT kép $(9)$.
- $\alpha = a, \beta = b, \gamma = c$, kết hợp $(4)$:
  $$\frac{(a + b + c)(a^3 + b^3 + c^3)}{4abc} \ge \frac{m_a^2}{a} + \frac{m_b^2}{b} + \frac{m_c^2}{c} \ge \frac{9(a^3 + b^3 + c^3)}{4(ab + bc + ca)}, \qquad (10)$$
  từ đó dùng Bunhiacovski suy ra $m_a + m_b + m_c \le \dfrac{a + b + c}{2}\sqrt{\dfrac{a^3 + b^3 + c^3}{abc}}$ $(11)$.
- $\alpha = b^2c^2, \beta = c^2a^2, \gamma = a^2b^2$:
  $$a m_a + b m_b + c m_c \le \frac{3}{2}\sqrt{a^2b^2 + b^2c^2 + c^2a^2}. \qquad (12)$$

### c) Chọn $M$ là điểm Lemoine $L$ của $\triangle ABC$
Ta có $LA = \dfrac{2m_a bc}{a^2 + b^2 + c^2}$, $LB = \dfrac{2m_b ac}{a^2 + b^2 + c^2}$, $LC = \dfrac{2m_c ab}{a^2 + b^2 + c^2}$. Thay vào $(*)$:

$$4(\alpha + \beta + \gamma)\bigl[\alpha(bcm_a)^2 + \beta(acm_b)^2 + \gamma(abm_c)^2\bigr] \ge (a^2 + b^2 + c^2)^2(a^2\beta\gamma + b^2\gamma\alpha + c^2\alpha\beta). \qquad (3^*)$$

- $\alpha = a, \beta = b, \gamma = c$: $4(bcm_a^2 + acm_b^2 + abm_c^2) \ge (a^2 + b^2 + c^2)^2$ $(13)$ (tương đương $ab(a-b)^2 + bc(b-c)^2 + ca(c-a)^2 \ge a^2(a-b)(a-c) + b^2(b-c)(b-a) + c^2(c-a)(c-b)$), kết hợp $(10)$ cho $(a+b+c)(a^3+b^3+c^3) \ge 4(bcm_a^2 + acm_b^2 + abm_c^2) \ge (a^2+b^2+c^2)^2$ $(14)$.
- $\alpha = \beta = \gamma = 1$: $(bcm_a)^2 + (cam_b)^2 + (abm_c)^2 \ge \dfrac{(a^2 + b^2 + c^2)^3}{12}$ $(15)$.
- $\alpha = a^3, \beta = b^3, \gamma = c^3$: $am_a^2 + bm_b^2 + cm_c^2 \ge \dfrac{(a^2 + b^2 + c^2)^2(ab + bc + ca)}{4(a^3 + b^3 + c^3)}$ $(16)$.

*(Lưu ý: nếu $x\overrightarrow{MA} + y\overrightarrow{MB} + z\overrightarrow{MC} = \overrightarrow{0}$ thì không chọn $\alpha, \beta, \gamma$ tỉ lệ với $x, y, z$ vì sẽ rơi vào dấu đẳng thức. Kì sau đăng tiếp.)*
