---
layout: thtt_article
title: "Vận dụng hệ thức Viète để giải một số bài toán tính giá trị của biểu thức"
slug: "02-van-dung-he-thuc-viete-tinh-gia-tri-bieu-thuc"
section: "Dành cho Trung học cơ sở"
author: "Đinh Văn Đông (GV THCS Thanh An – Thanh Hà – Hải Dương)"
issue: 420
month: "06"
year: 2012
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/420/02-van-dung-he-thuc-viete-tinh-gia-tri-bieu-thuc/
---

*Tính giá trị của biểu thức là một dạng toán thường gặp trong chương trình THCS, trong đó một số bài toán tính giá trị của biểu thức có liên quan đến việc vận dụng định lí Viète đòi hỏi sự vận dụng sáng tạo và linh hoạt. Bài viết này xin đưa ra một số bài tập để bạn đọc tham khảo.*

---

**Bài toán 1.** *Gọi $x_1, x_2$ ($x_1 > x_2$) là các nghiệm của phương trình bậc hai*

$$x^2 - \frac{\sqrt{85}}{4}x + \frac{21}{16} = 0.$$

*Không giải phương trình, hãy tính giá trị của biểu thức $x_1^3 - x_2^3$.*

**Lời giải.** Phương trình đã cho có $\Delta = \dfrac{1}{16} > 0$, nên luôn có hai nghiệm phân biệt $x_1, x_2$ ($x_1 > x_2$). Áp dụng định lí Viète, ta có

$$x_1 + x_2 = \frac{\sqrt{85}}{4}, \quad x_1 x_2 = \frac{21}{16}.$$

Do $x_1 > x_2$ nên

$$x_1 - x_2 = \sqrt{(x_1 - x_2)^2} = \sqrt{x_1^2 + x_2^2 - 2x_1 x_2} = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2}.$$

Từ đó

$$x_1^3 - x_2^3 = (x_1 - x_2)(x_1^2 + x_1 x_2 + x_2^2) = \sqrt{(x_1 + x_2)^2 - 4x_1 x_2}\cdot\big((x_1 + x_2)^2 - x_1 x_2\big)$$

$$= \sqrt{\frac{85}{16} - \frac{84}{16}}\cdot\left(\frac{85}{16} - \frac{21}{16}\right) = 1. \quad \blacksquare$$

---

**Bài toán 2.** *Gọi $x_1, x_2, x_3, x_4$ là bốn nghiệm của phương trình*

$$(x + 1)(x + 3)(x + 5)(x + 7) = 1.$$

*Tính giá trị của biểu thức $x_1 x_2 x_3 x_4$.*

*(Đề thi tuyển sinh lớp 10 THPT, tỉnh Hải Dương, năm học 2005 – 2006)*

**Lời giải.** Phương trình đã cho tương đương với

$$(x^2 + 8x + 7)(x^2 + 8x + 15) = 1$$

$$\Leftrightarrow \big((x^2 + 8x + 11) - 4\big)\big((x^2 + 8x + 11) + 4\big) = 1$$

$$\Leftrightarrow (x^2 + 8x + 11)^2 - 16 = 1$$

$$\Leftrightarrow (x^2 + 8x + 11)^2 = 17$$

$$\Leftrightarrow \left[\begin{array}{ll} x^2 + 8x + 11 - \sqrt{17} = 0 & (1) \\ x^2 + 8x + 11 + \sqrt{17} = 0. & (2) \end{array}\right.$$

Phương trình (1) có $\Delta'_1 = 5 + \sqrt{17} > 0$, nên luôn có hai nghiệm $x_1, x_2$.

Phương trình (2) có $\Delta'_2 = 5 - \sqrt{17} > 0$, nên luôn có hai nghiệm $x_3, x_4$.

Theo định lí Viète, ta có

$$x_1 x_2 = 11 - \sqrt{17}; \quad x_3 x_4 = 11 + \sqrt{17}.$$

Suy ra $x_1 x_2 x_3 x_4 = (11 - \sqrt{17})(11 + \sqrt{17}) = 104. \quad \blacksquare$

---

**Bài toán 3.** *Gọi $x_1, x_2$ là các nghiệm của phương trình $x^2 + 2004x + 1 = 0$ và $x_3, x_4$ là các nghiệm của phương trình $x^2 + 2005x + 1 = 0$. Tính giá trị của biểu thức*

$$(x_1 + x_3)(x_2 + x_3)(x_1 - x_4)(x_2 - x_4).$$

*(Đề thi chọn học sinh giỏi lớp 9, tỉnh Hải Dương, năm học 2004 – 2005)*

**Lời giải.** Dễ thấy các PT đã cho luôn có hai nghiệm, nên theo định lí Viète ta có

$$x_1 + x_2 = -2004; \quad x_3 + x_4 = -2005; \quad x_1 x_2 = x_3 x_4 = 1.$$

Do vậy

$$(x_1 + x_3)(x_2 + x_3)(x_1 - x_4)(x_2 - x_4)$$

$$= \big(x_1 x_2 + (x_1 + x_2)x_3 + x_3^2\big)\big(x_1 x_2 - (x_1 + x_2)x_4 + x_4^2\big)$$

$$= (1 - 2004x_3 + x_3^2)(1 + 2004x_4 + x_4^2)$$

$$= (x_3^2 + 2005x_3 + 1 - 4009x_3)(x_4^2 + 2005x_4 + 1 - x_4)$$

$$= (-4009x_3)(-x_4) = 4009 x_3 x_4 = 4009. \quad \blacksquare$$

---

**Bài toán 4.** *Giả sử $x_1, x_2$ là hai nghiệm của phương trình $x^2 - 3\sqrt{2}x - \sqrt{2} = 0$. Tính giá trị của biểu thức*

$$A = \frac{2}{3\sqrt{2}x_1 + x_2^2 - 3\sqrt{2}} + \frac{3\sqrt{2}x_2 + x_1^2 - 3\sqrt{2}}{2}.$$

**Lời giải.** Vì $x_1, x_2$ là hai nghiệm của phương trình $x^2 - 3\sqrt{2}x - \sqrt{2} = 0$ nên ta có $x_1^2 = 3\sqrt{2}x_1 + \sqrt{2}$; $x_2^2 = 3\sqrt{2}x_2 + \sqrt{2}$ và $x_1 + x_2 = 3\sqrt{2}$. Do đó

$$A = \frac{2}{3\sqrt{2}x_1 + 3\sqrt{2}x_2 + \sqrt{2} - 3\sqrt{2}} + \frac{3\sqrt{2}x_2 + 3\sqrt{2}x_1 + \sqrt{2} - 3\sqrt{2}}{2}$$

$$= \frac{2}{3\sqrt{2}(x_1 + x_2) - 2\sqrt{2}} + \frac{3\sqrt{2}(x_1 + x_2) - 2\sqrt{2}}{2}$$

$$= \frac{2}{9\cdot 2 - 2\sqrt{2}} + \frac{9\cdot 2 - 2\sqrt{2}}{2} = \frac{1}{9 - \sqrt{2}} + 9 - \sqrt{2} = \frac{84 - 18\sqrt{2}}{9 - \sqrt{2}}. \quad \blacksquare$$

---

**Bài toán 5.** *Giả sử phương trình $ax^2 + bx + c = 0$ ($a \ne 0$) có hai nghiệm $x_1, x_2$ thỏa mãn $ax_1 + bx_2 + c = 0$. Tính giá trị của biểu thức $M = a^2 c + ac^2 + b^3 - 3abc$.*

*(Đề thi tuyển sinh lớp 10 THPT chuyên Nguyễn Trãi, Hải Dương, năm học 2005 – 2006)*

**Lời giải.** Theo định lí Viète, ta có

$$x_1 + x_2 = -\frac{b}{a}; \quad x_1 x_2 = \frac{c}{a},$$

suy ra

$$0 = x_1 + \frac{b}{a}x_2 + \frac{c}{a} = x_1 - x_2(x_1 + x_2) + x_1 x_2 = x_1 - x_2^2 \Rightarrow x_1 = x_2^2.$$

Từ đó có $x_2 + x_2^2 = -\dfrac{b}{a}$; $x_2^3 = \dfrac{c}{a}$.

Do đó

$$\frac{M}{a^3} = \frac{c}{a} + \left(\frac{c}{a}\right)^2 + \left(\frac{b}{a}\right)^3 - 3\cdot\frac{b}{a}\cdot\frac{c}{a} = x_2^3 + x_2^6 - (x_2 + x_2^2)^3 + 3(x_2 + x_2^2)x_2^3 = 0.$$

Vậy $M = 0. \quad \blacksquare$

---

**Bài toán 6.** *Tìm số nguyên lớn nhất không vượt quá $(7 + 4\sqrt{3})^7$.*

**Lời giải.** Đặt $x = 7 + 4\sqrt{3}$; $y = 7 - 4\sqrt{3}$, thì $x + y = 14$, $xy = 1$.

Từ đó suy ra $x, y$ là nghiệm của phương trình $x^2 - 14x + 1 = 0$. Ta có

$$x^2 + y^2 = (x + y)^2 - 2xy = 14^2 - 2 = 194.$$

$$x^3 + y^3 = (x + y)(x^2 - xy + y^2) = 14\cdot 193 = 2702.$$

$$x^4 + y^4 = (x^2 + y^2)^2 - 2x^2 y^2 = 194^2 - 2 = 37634.$$

$$x^7 + y^7 = (x^3 + y^3)(x^4 + y^4) - x^3 y^3(x + y) = 2702\cdot 37634 - 14 = 1016870454.$$

Vì $0 < y^7 = (7 - 4\sqrt{3})^7 < 1$ nên

$$1016870453 < x^7 < 1016870454.$$

Suy ra số nguyên lớn nhất không vượt quá $(7 + 4\sqrt{3})^7$ là $1016870453. \quad \blacksquare$

---

## Bài tập tự luyện

1. Gọi $x_1, x_2, x_3, x_4$ là bốn nghiệm của phương trình $(x + 2)(x + 4)(x + 6)(x + 8) = 1$. Tính giá trị của biểu thức $x_1 x_2 x_3 x_4$.
2. Cho phương trình $x^2 - 3ax - a = 0$ có hai nghiệm phân biệt $x_1, x_2$.
   - a) Tính theo $a$ giá trị của biểu thức
     $$A = \frac{a^2}{3ax_1 + x_2^2 + 3a} + \frac{3ax_2 + x_1^2 + 3a}{a^2}.$$
   - b) Tìm giá trị nhỏ nhất của biểu thức $A$. *(Đề thi chọn học sinh giỏi lớp 9 tỉnh Quảng Ninh, năm học 2004 – 2005)*
3. Giả sử $x_1, x_2$ là hai nghiệm của phương trình $x^2 + ax + 1 = 0$ và $x_3, x_4$ là hai nghiệm của phương trình $x^2 + bx + 1 = 0$. Tính giá trị của biểu thức
   $$M = (x_1 - x_3)(x_2 - x_3)(x_1 + x_4)(x_2 + x_4).$$
