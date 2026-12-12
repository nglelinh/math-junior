---
layout: thtt_article
title: "Bất đẳng thức Klamkin và áp dụng"
slug: 04-bat-dang-thuc-klamkin-va-ap-dung
section: "Phương pháp giải toán"
author: "Tạ Duy Phượng (Viện Toán học), Hoàng Minh Quân (GV THPT Ngọc Tảo, Hà Nội) & Ngụy Phan Tiến (GV THPT Yên Dũng 3, Bắc Giang)"
issue: 506
month: "08"
year: 2019
magazine_pages: "12–17"
pages: [14, 15, 16, 17, 18, 19]
lang: vi
permalink: /thtt/506/04-bat-dang-thuc-klamkin-va-ap-dung/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Trong bài báo này, ta dùng các kí hiệu quen thuộc của $\triangle ABC$: góc $A, B, C$; cạnh $a, b, c$; nửa chu vi $p$; diện tích $S$; bán kính $R, r, r_a$; khoảng cách từ điểm $P$ đến ba đỉnh $R_1, R_2, R_3$ và đến ba cạnh $r_1, r_2, r_3$; đường cao $h_a$, trung tuyến $m_a$.

**Định lí 1.1 (BĐT Klamkin, 1975).** *Cho $\triangle ABC$ tùy ý và điểm $P$ bất kì trong mặt phẳng tam giác. Với mọi số thực $x, y, z$ ta có*

$$(x + y + z)(xR_1^2 + yR_2^2 + zR_3^2) \ge yza^2 + zxb^2 + xyc^2. \quad (1)$$

**Chứng minh.** Từ $(x\overrightarrow{PA} + y\overrightarrow{PB} + z\overrightarrow{PC})^2 \ge 0$ và $2\overrightarrow{PA}\cdot\overrightarrow{PB} = PA^2 + PB^2 - c^2$ (cùng hai đẳng thức tương tự), thu gọn ta được (1). Đẳng thức xảy ra $\Leftrightarrow x\overrightarrow{PA} + y\overrightarrow{PB} + z\overrightarrow{PC} = \vec{0}$.

## Ứng dụng của bất đẳng thức Klamkin

- **Bất đẳng thức 1.** Với $x = y = z = 1$: $PA^2 + PB^2 + PC^2 \ge \dfrac{1}{3}(a^2 + b^2 + c^2)$ (đẳng thức khi $P$ là trọng tâm).
- **Bất đẳng thức 2 (Weitzenböck).** Với $x = a^2, y = b^2, z = c^2$ và $P \equiv O$: $R^2(a^2 + b^2 + c^2)^2 \ge 3a^2b^2c^2 \Rightarrow a^2 + b^2 + c^2 \ge 4S\sqrt{3}$.
- **Bất đẳng thức 3 (Euler).** Với $x = a, y = b, z = c$ và $P \equiv O$: $R^2(a + b + c)^2 \ge abc(a + b + c) \Rightarrow R^2 \ge \dfrac{abc}{2p} = 2Rr \Leftrightarrow R \ge 2r$.
- **Bất đẳng thức 4.** Với $x = \dfrac{1}{m_a}, y = \dfrac{1}{m_b}, z = \dfrac{1}{m_c}$ và $P \equiv G$: $(m_a^2 + m_b^2 + m_c^2)(m_a + m_b + m_c) \ge \dfrac{9}{4}(m_a a^2 + m_b b^2 + m_c c^2)$.

**Bổ đề 1.** Trong mọi $\triangle ABC$ với trực tâm $H$, ta có $HA = 2R\cos A$, $HB = 2R\cos B$, $HC = 2R\cos C$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-04-klamkin-bo-de1.svg' | relative_url }}" alt="Hình vẽ Bổ đề 1">
<figcaption>Hình vẽ Bổ đề 1: $HA = BK = 2OI = 2R\cos A$.</figcaption>
</figure>

- **Bất đẳng thức 5.** Với $x = a, y = b, z = c$ và $P \equiv H$, áp dụng Bổ đề 1 và định lí hàm số sin ta được:

$$\sin A\cos^2 A + \sin B\cos^2 B + \sin C\cos^2 C \ge \sin A\sin B\sin C.$$

## Một số hệ quả quan trọng qua phép nghịch đảo

**Bổ đề 2.** Nếu bất đẳng thức $f(a, b, c, R_1, R_2, R_3) \ge 0$ đúng với mọi $\triangle ABC$ và mọi điểm $P$, thì qua phép nghịch đảo tâm $P$ hệ số $R_1 R_2 R_3$ ta cũng có $f(aR_1, bR_2, cR_3, R_2 R_3, R_3 R_1, R_1 R_2) \ge 0$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-05-klamkin-nghich-dao.svg' | relative_url }}" alt="Minh họa phép nghịch đảo Bổ đề 2">
<figcaption>Hình vẽ Bổ đề 2: phép nghịch đảo tâm $P$.</figcaption>
</figure>

**Hệ quả 1 (Jian Liu, 2008).** Với mọi $x, y, z > 0$ và mọi điểm $P$:

$$\frac{R_1^2}{x} + \frac{R_2^2}{y} + \frac{R_3^2}{z} \ge \frac{aR_1 + bR_2 + cR_3}{\sqrt{yz + zx + xy}}. \quad (2)$$

Từ (2) và dạng tương đương $\dfrac{(R_2 R_3)^2}{yz} + \dfrac{(R_3 R_1)^2}{zx} + \dfrac{(R_1 R_2)^2}{xy} \ge \left(\dfrac{aR_1 + bR_2 + cR_3}{x + y + z}\right)^2$ (4), ta chứng minh hàng loạt BĐT đẹp:
- **Bất đẳng thức 6.** Kết hợp $aR_1 + bR_2 + cR_3 \ge 4S$ (qua tam giác trung bình đảo $A'B'C'$) suy ra $\dfrac{R_1^2}{x} + \dfrac{R_2^2}{y} + \dfrac{R_3^2}{z} \ge \dfrac{4S}{\sqrt{yz + zx + xy}}$.

<figure class="thtt-fig">
<img src="{{ '/public/thtt/506/figures/hinh-06-klamkin-bdt6.svg' | relative_url }}" alt="Hình vẽ chứng minh Bất đẳng thức 6">
<figcaption>Hình vẽ chứng minh $aR_1 + bR_2 + cR_3 \ge 4S$.</figcaption>
</figure>

- **Bất đẳng thức 7 (Hayashi).** Thay $x = aR_1, y = bR_2, z = cR_3$ vào (4): $\dfrac{R_1 R_2}{ab} + \dfrac{R_2 R_3}{bc} + \dfrac{R_3 R_1}{ca} \ge 1$.
- **Bất đẳng thức 8.** Thay $x = \frac{1}{a}, y = \frac{1}{b}, z = \frac{1}{c}$ vào (2): $\dfrac{aR_1^2 + bR_2^2 + cR_3^2}{aR_1 + bR_2 + cR_3} \ge \sqrt{2Rr}$.
- **Bất đẳng thức 9 (Hayashi tổng quát).** $\dfrac{R_2 R_3}{yzbc} + \dfrac{R_3 R_1}{zxca} + \dfrac{R_1 R_2}{xyab} \ge \left(\dfrac{aR_1 + bR_2 + cR_3}{xaR_1 + ybR_2 + zcR_3}\right)^2$.
- **Bất đẳng thức 10.** $(R_2 R_3 + R_3 R_1 + R_1 R_2)(R_1 + R_2 + R_3)^2 \ge (aR_1 + bR_2 + cR_3)^2$.
- **Bất đẳng thức 11.** $\dfrac{R_1^2}{r_a} + \dfrac{R_2^2}{r_b} + \dfrac{R_3^2}{r_c} \ge \dfrac{aR_1 + bR_2 + cR_3}{p}$.
- **Bất đẳng thức 12.** $\dfrac{R_1^2}{h_a} + \dfrac{R_2^2}{h_b} + \dfrac{R_3^2}{h_c} \ge 4r$.

**Hệ quả 2 (Jian Liu, 2011).** $\dfrac{R_2^2 + R_3^2}{a^2}x^2 + \dfrac{R_3^2 + R_1^2}{b^2}y^2 + \dfrac{R_1^2 + R_2^2}{c^2}z^2 \ge \dfrac{2}{3}(yz + zx + xy)$. Từ đó suy ra:
- **Bất đẳng thức 13.** $\sum_{\text{cyc}} \dfrac{bc}{\sqrt{(R_3^2 + R_1^2)(R_1^2 + R_2^2)}} \le \dfrac{9}{2}$.
- **Bất đẳng thức 14.** $(R_2^2 + R_3^2)(R_3^2 + R_1^2)(R_1^2 + R_2^2) \ge \dfrac{8}{27}(abc)^2$.
- **Bất đẳng thức 15.** $\dfrac{\sqrt{R_2^2 + R_3^2}}{a} + \dfrac{\sqrt{R_3^2 + R_1^2}}{b} + \dfrac{\sqrt{R_1^2 + R_2^2}}{c} \ge \sqrt{6}$.
- **Bất đẳng thức 16.** $\dfrac{\sqrt{R_2^2 + R_3^2}}{a}x^2 + \dfrac{\sqrt{R_3^2 + R_1^2}}{b}y^2 + \dfrac{\sqrt{R_1^2 + R_2^2}}{c}z^2 \ge \sqrt{\dfrac{2}{3}}(yz + zx + xy)$.
- **Bất đẳng thức 17.** $\sqrt{R_2^2 + R_3^2} + \sqrt{R_3^2 + R_1^2} + \sqrt{R_1^2 + R_2^2} \ge \sqrt{\dfrac{2}{3}}(\sqrt{bc} + \sqrt{ca} + \sqrt{ab})$.

**Ba giả thuyết mở (Jian Liu, 2011):**
1. $\sqrt{R_2^2 + R_3^2} + \sqrt{R_3^2 + R_1^2} + \sqrt{R_1^2 + R_2^2} \ge \sqrt{\dfrac{2}{3}}(a + b + c)$.
2. $\dfrac{(R_2 + R_3)^2 R_1^2}{a^4} + \dfrac{(R_3 + R_1)^2 R_2^2}{b^4} + \dfrac{(R_1 + R_2)^2 R_3^2}{c^4} \ge \dfrac{4}{3}$.
3. $\dfrac{r_2^2 + r_3^2}{\sin^2 A} + \dfrac{r_3^2 + r_1^2}{\sin^2 B} + \dfrac{r_1^2 + r_2^2}{\sin^2 C} \ge \dfrac{2}{9}(R_1 + R_2 + R_3)^2$.
