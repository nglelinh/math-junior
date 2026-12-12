---
layout: thtt_article
title: "Phương trình bậc ba và các hệ thức hình học trong tam giác"
slug: "05-phuong-trinh-bac-ba-va-cac-he-thuc-hinh-hoc-trong-tam-giac"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Tạ Duy Phượng (Viện Toán học)"
issue: 337
month: "07"
year: 2005
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/337/05-phuong-trinh-bac-ba-va-cac-he-thuc-hinh-hoc-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/337/photos/banner-tim-hieu-sau.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm toán học sơ cấp">
</figure>

Trong bài này, ta ký hiệu: $A, B, C$ là ba góc và $a, b, c$ là ba cạnh tương ứng của tam giác $ABC$; $R, r, r_a, r_b, r_c$ theo thứ tự là bán kính đường tròn ngoại tiếp, nội tiếp và các đường tròn bàng tiếp ứng với góc $A, B, C$; $h_a, h_b, h_c$ là các đường cao tương ứng với các cạnh $a, b, c$; $S$ là diện tích; $p$ là nửa chu vi tam giác; $x = p - a$, $y = p - b$, $z = p - c$.

Chúng ta sẽ chỉ ra rằng, các yếu tố hình học (cạnh, đường cao, bán kính đường tròn bàng tiếp,...) của tam giác chính là *nghiệm của phương trình bậc ba* có các hệ số chứa ba yếu tố $R, r, p$. Chính vì thế mà người ta gọi $R, r, p$ là các yếu tố cơ bản của tam giác.

Từ đó, theo tính chất nghiệm của phương trình bậc ba, ta suy ra rất nhiều hệ thức hình học thú vị trong tam giác, trong đó có nhiều hệ thức còn ít được biết đến.

### 1. Nghiệm của phương trình bậc ba

Có thể chứng minh được các tính chất sau đây của phương trình bậc ba

$$t^3 + at^2 + bt + c = 0 \qquad (1.1)$$

**Định lý 1.** Nghiệm $t_1, t_2, t_3$ của phương trình bậc ba $(1.1)$ có các tính chất sau:

1. $t_1 + t_2 + t_3 = -a$.
2. $t_1t_2 + t_2t_3 + t_3t_1 = b$.
3. $t_1t_2t_3 = -c$.
4. $t_1^2 + t_2^2 + t_3^2 = a^2 - 2b$.
5. $(t_1 + t_2)(t_2 + t_3)(t_3 + t_1) = -ab + c$.
6. $t_1^3 + t_2^3 + t_3^3 = -a^3 + 3ab - 3c$.
7. $t_1^4 + t_2^4 + t_3^4 = a^4 - 2a^2b + 2b^2 + 4ac$.
8. $\dfrac{t_1 + t_2}{t_3} + \dfrac{t_1 + t_3}{t_2} + \dfrac{t_3 + t_2}{t_1} = \dfrac{ab - 3c}{c}$.
9. Với mọi $k$ và $l$ ta có: $(k + lt_1)(k + lt_2)(k + lt_3) = k^3 - k^2la + kl^2b - l^3c$.
   - *Hệ quả 1.* $(1 - t_1)(1 - t_2)(1 - t_3) = 1 + a + b + c$.
   - *Hệ quả 2.* $(1 + t_1)(1 + t_2)(1 + t_3) = 1 - a + b - c$.
10. $t_1^2t_2^2 + t_2^2t_3^2 + t_3^2t_1^2 = b^2 - 2ac$.
11. $(t_1 + t_2 - t_3)(t_2 + t_3 - t_1)(t_3 + t_1 - t_2) = a^3 - 4ab + 8c$.
12. $(t_1 - t_2)^2(t_2 - t_3)^2(t_3 - t_1)^2 = -4a^3c + a^2b^2 + 18abc - 4b^3 - 27c^2$.

**Định lý 2.** Phương trình bậc ba $(1.1)$ có các nghiệm thực $t_1, t_2, t_3$ khi và chỉ khi

$$-4a^3c + a^2b^2 + 18abc - 4b^3 - 27c^2 \ge 0. \qquad (1.2)$$

**Định lý 3.** Phương trình $(1.1)$ có ba nghiệm dương khi và chỉ khi có $(1.2)$ và

$$a < 0,\ b > 0,\ c < 0. \qquad (1.3)$$

**Định lý 4.** Nghiệm của $(1.1)$ là ba cạnh tam giác khi và chỉ khi có $(1.2)$, $(1.3)$ và

$$a^3 - 4ab + 8c > 0. \qquad (1.4)$$

### 2. Phương trình bậc ba của tam giác

**Mệnh đề 1.** Các cạnh của tam giác là nghiệm của phương trình

$$t^3 - 2pt^2 + (p^2 + r^2 + 4Rr)t - 4pRr = 0. \qquad (2.1)$$

*Chứng minh.* Giả sử $a$ là độ dài một cạnh của tam giác. Ta có:

$$a = 2R\sin A = 4R\sin\frac{A}{2}\cos\frac{A}{2} \qquad (*)$$

và

$$p - a = r\cot\frac{A}{2} = r\frac{\cos\frac{A}{2}}{\sin\frac{A}{2}}. \qquad (**)$$

Chia $(*)$ cho $(**)$ được: $\sin^2\dfrac{A}{2} = \dfrac{ar}{4R(p - a)}$.

Nhân $(*)$ với $(**)$ được: $\cos^2\dfrac{A}{2} = \dfrac{a(p - a)}{4Rr}$.

Chứng tỏ:

$$\frac{ar}{4R(p - a)} + \frac{a(p - a)}{4Rr} = 1.$$

Quy đồng mẫu số và nhóm số hạng ta có:

$$a^3 - 2a^2p + (r^2 + p^2 + 4Rr)a - 4Rrp = 0,$$

hay $a$ là nghiệm của phương trình $(2.1)$.

**Mệnh đề 2.** $\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}$ là nghiệm của

$$4pRrt^3 - (p^2 + 4Rr + r^2)t^2 + 2pt - 1 = 0. \qquad (2.2)$$

**Mệnh đề 3.** $x, y, z$ là nghiệm của phương trình

$$t^3 - pt^2 + r(4R + r)t - pr^2 = 0. \qquad (2.3)$$

*Chứng minh.* Thay $a$ bằng $p - (p - a)$ vào $(2.1)$ và khai triển, ta đi đến

$$(p - a)^3 - p(p - a)^2 + r(r + 4R)(p - a) - pr^2 = 0.$$

Vậy $x = p - a$ là nghiệm của $(2.3)$.

*Nhận xét.* $x = p - a$, $y = p - b$, $z = p - c$ chính là các độ dài của các tiếp tuyến xuất phát từ các đỉnh $A, B, C$ tương ứng.

**Mệnh đề 4.** $\dfrac{1}{x}, \dfrac{1}{y}, \dfrac{1}{z}$ là nghiệm của

$$pr^2t^3 - r(4R + r)t^2 + pt - 1 = 0. \qquad (2.4)$$

**Mệnh đề 5.** $h_a, h_b, h_c$ là nghiệm của

$$2Rt^3 - (p^2 + r^2 + 4Rr)t^2 + 4p^2rt - 4p^2r^2 = 0. \qquad (2.5)$$

*Chứng minh.* Thay $a = \dfrac{2pr}{h_a}$ vào $(2.1)$:

$$\left(\frac{2pr}{h_a}\right)^3 - 2p\left(\frac{2pr}{h_a}\right)^2 + (p^2 + r^2 + 4Rr)\frac{2pr}{h_a} - 4pRr = 0.$$

Quy đồng mẫu số ta được:

$$2Rh_a^3 - (p^2 + r^2 + 4Rr)h_a^2 + 4p^2rh_a - 4p^2r^2 = 0.$$

Vậy $h_a$ là nghiệm của $(2.5)$.

**Mệnh đề 6.** $\dfrac{1}{h_a}, \dfrac{1}{h_b}, \dfrac{1}{h_c}$ là nghiệm của

$$4p^2r^2t^3 - 4p^2rt^2 + (p^2 + r^2 + 4Rr)t - 2R = 0. \qquad (2.6)$$

**Mệnh đề 7.** $r_a, r_b, r_c$ là nghiệm của

$$t^3 - (4R + r)t^2 + p^2t - p^2r = 0. \qquad (2.7)$$

*Chứng minh.* Thay $\dfrac{1}{x} = \dfrac{r_a}{pr}$ vào $(2.4)$:

$$pr^2\left(\frac{r_a}{pr}\right)^3 - r(4R + r)\left(\frac{r_a}{pr}\right)^2 + p\left(\frac{r_a}{pr}\right) - 1 = 0.$$

Quy đồng mẫu số ta đi đến:

$$r_a^3 - (4R + r)r_a^2 + p^2r_a - p^2r = 0.$$

Vậy $r_a$ là nghiệm của phương trình $(2.7)$.

**Mệnh đề 8.** $\dfrac{1}{r_a}, \dfrac{1}{r_b}, \dfrac{1}{r_c}$ là nghiệm của

$$p^2rt^3 - p^2t^2 + (4R + r)t - 1 = 0. \qquad (2.8)$$

### 3. Đẳng thức hình học trong tam giác

Áp dụng các tính chất nêu trong §1 của $(1.1)$ vào các phương trình $(2.1)$–$(2.8)$, ta có thể chứng minh các hệ thức sau đây:

1. $ab + bc + ac = p^2 + r^2 + 4Rr$.
2. $a^2 + b^2 + c^2 = 2(p^2 - r^2 - 4Rr)$.
3. $2(ab + ac + bc) = a^2 + b^2 + c^2 + 4r(r + 4R)$.
4. *(Vô địch Áo, 1971)* Ký hiệu $G$ là trọng tâm tam giác $ABC$, các góc $\widehat{GAB} = \alpha, \widehat{GBC} = \beta, \widehat{GCA} = \gamma$. Khi đó:
   - 4a) $GA^2 + GB^2 + GC^2 = \dfrac{1}{3}(a^2 + b^2 + c^2)$.
   - 4b) $\cot\alpha + \cot\beta + \cot\gamma = \dfrac{3(a^2 + b^2 + c^2)}{4S}$.
   - 4c) $\cot\alpha + \cot\beta + \cot\gamma = \dfrac{3}{2}\dfrac{p^2 - r^2 - 4Rr}{pr}$.
5. $m_a^2 + m_b^2 + m_c^2 = \dfrac{3}{4}(a^2 + b^2 + c^2) = \dfrac{3}{2}(p^2 - r^2 - 4Rr)$.
6. $abc = 4pRr = 4RS$.
7. $h_ah_bh_c = \dfrac{2p^2r^2}{R}$.
8. $(a + b)(b + c)(a + c) = 2p(p^2 + r^2 + 2Rr)$.
9. $a^3 + b^3 + c^3 = 2p(p^2 - 3r^2 - 6Rr)$.
10. $(a + b - c)(b + c - a)(a + c - b) = 8xyz = 8pr^2$.
11. $\dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c} = \dfrac{p^2 + r^2 + 4Rr}{4pRr}$.
12. $a^4 + b^4 + c^4 = 2\bigl(p^4 - (4R + 3r)2rp^2 + r^2(4R + r)^2\bigr)$.
   - 12b) *(ĐH Dân lập Hùng Vương, 2000)* $2(a^2b^2 + b^2c^2 + c^2a^2) - (a^4 + b^4 + c^4) = 16p^2r^2 = 16S^2$.
13. $\dfrac{a + b}{c} + \dfrac{b + c}{a} + \dfrac{a + c}{b} = \dfrac{p^2 + r^2 - 2Rr}{2Rr}$.
14. $xy + yz + zx = r(4R + r)$.
15. $x^2 + y^2 + z^2 = p^2 - 2r(4R + r)$.
16. $x^3 + y^3 + z^3 = p^3 - 12Rrp$.
17. $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = \dfrac{4R + r}{pr}$.
18. $\dfrac{1}{xy} + \dfrac{1}{yz} + \dfrac{1}{zx} = \dfrac{1}{r^2}$.
19. $\dfrac{a}{yz} + \dfrac{b}{zx} + \dfrac{c}{xy} = \dfrac{2(4R + r)}{pr}$.
20. $\dfrac{a^2}{x} + \dfrac{b^2}{y} + \dfrac{c^2}{z} = \dfrac{4p(R - r)}{r}$.
21. $\dfrac{a^2}{yz} + \dfrac{b^2}{zx} + \dfrac{c^2}{xy} = \dfrac{4(R + r)}{r}$.
22. $h_a + h_b + h_c = \dfrac{1}{2R}(p^2 + r^2 + 4Rr)$.
23. $r_a + r_b + r_c = 4R + r$.
24. $r_ar_br_c = p^2r$.
25. $h_ah_b + h_bh_c + h_ch_a = \dfrac{2p^2r}{R}$.
26. $(h_a + h_b)(h_b + h_c)(h_c + h_a) = \dfrac{p^2r(p^2 + r^2 + 2Rr)}{R^2}$.
27. $\dfrac{(a + b)c}{ab} + \dfrac{(b + c)a}{bc} + \dfrac{(a + c)b}{ac} = \dfrac{h_b + h_c}{h_a} + \dfrac{h_a + h_c}{h_b} + \dfrac{h_a + h_b}{h_c} = \dfrac{p^2 + r^2 - 2Rr}{2Rr}$.
28. $r_ar_b + r_br_c + r_cr_a = p^2$.
29. $r_a^2 + r_b^2 + r_c^2 = (4R + r)^2 - 2p^2$.
30. $r_a^3 + r_b^3 + r_c^3 = (4R + r)^3 - 12p^2R$.
31. $(r_a + r_b)(r_b + r_c)(r_c + r_a) = 4p^2R$.
32. $\dfrac{1}{h_a} + \dfrac{1}{h_b} + \dfrac{1}{h_c} = \dfrac{1}{r_a} + \dfrac{1}{r_b} + \dfrac{1}{r_c} = \dfrac{1}{r}$.
33. $\dfrac{a}{x} + \dfrac{b}{y} + \dfrac{c}{z} = \dfrac{r_a + r_b}{r_c} + \dfrac{r_b + r_c}{r_a} + \dfrac{r_c + r_a}{r_b} = \dfrac{4R - 2r}{r}$.
34. $\dfrac{1}{r_ar_b} + \dfrac{1}{r_br_c} + \dfrac{1}{r_cr_a} = \dfrac{4R + r}{p^2r}$.
35. $(r + r_a)(r + r_b)(r + r_c) = 2r(2Rr + p^2 + r^2)$.
36. $\dfrac{1}{r_a^3} + \dfrac{1}{r_b^3} + \dfrac{1}{r_c^3} = \dfrac{p^2 - 12Rr}{p^2r^3} = \dfrac{1}{r^3} - \dfrac{12R}{S^2}$.

Tổ hợp các đẳng thức trên, ta suy ra nhiều đẳng thức không kém phần thú vị khác. Thí dụ, từ $(2)$ và Định lý hàm số sin ta có:

37. $a\sin A + b\sin B + c\sin C = \dfrac{p^2 - r^2 - 4Rr}{R}$.

Từ $(6)$ và $(10)$ suy ra:

38. $\dfrac{xyz}{abc} = \dfrac{r}{4R}$.

Từ $(1)$, $(22)$ và Định lý hàm số sin ta có:

39. $h_a + h_b + h_c = b\sin C + c\sin A + a\sin B = \dfrac{bc + ac + ab}{2R} = \dfrac{1}{2R}(p^2 + r^2 + 4Rr)$.

Từ $(7)$ và $(25)$ suy ra:

40. $r(h_ah_b + h_bh_c + h_ch_a) = h_ah_bh_c$.

Từ $(24)$ và $(28)$ suy ra:

41. $r(r_ar_b + r_br_c + r_cr_a) = r_ar_br_c$.

Từ $(28)$ và $(31)$ suy ra:

42. $4R(r_ar_b + r_br_c + r_cr_a) = (r_a + r_b)(r_b + r_c)(r_c + r_a)$.

Từ $(8)$ và $(26)$ suy ra:

43. $\dfrac{h_b + h_c}{b + c}\cdot\dfrac{h_a + h_c}{a + c}\cdot\dfrac{h_a + h_b}{a + b} = \dfrac{pr}{2R^2}$.

Kết hợp $S = pr$ với $(7)$, $(10)$, $(24)$ suy ra:

44. $S = \sqrt{p(p - a)(p - b)(p - c)} = \sqrt{\dfrac{1}{2}Rh_ah_bh_c} = \sqrt{rr_ar_br_c}$.

*(Kì sau đăng tiếp)*
