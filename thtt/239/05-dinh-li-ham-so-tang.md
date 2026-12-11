---
layout: thtt_article
title: "Định lí hàm số tang"
slug: "05-dinh-li-ham-so-tang"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Lê Quốc Hán (Nghệ An)"
issue: 239
month: "05"
year: 1997
magazine_pages: "12"
pages: "12"
lang: vi
permalink: /thtt/239/05-dinh-li-ham-so-tang/
---

Trong các sách giáo khoa phổ thông trước kia, định lí hàm số tang được phát biểu dưới dạng: Trong $\triangle ABC$, ta có:
$$\frac{a - b}{a + b} = \frac{\operatorname{tg}\dfrac{A - B}{2}}{\operatorname{tg}\dfrac{A + B}{2}}.$$

Trong bài báo này, ta sẽ nêu lên một dạng khác của định lí hàm số tang: Trong $\triangle ABC$, ta có:
$$\operatorname{tg}\frac{A}{2} = \sqrt{\frac{(p - b)(p - c)}{p(p - a)}} \tag{*}$$
trong đó $p = \dfrac{a + b + c}{2}$.

Công thức $(*)$ có nhiều phương pháp chứng minh. Sau đây, ta chứng minh $(*)$ bằng cách dùng định lí hàm số côsin. Ta có:
$$\begin{aligned}
\operatorname{tg}^2\frac{A}{2} &= \frac{\sin^2\dfrac{A}{2}}{\cos^2\dfrac{A}{2}} = \frac{1 - \cos A}{1 + \cos A} \\
&= \left(1 - \frac{b^2 + c^2 - a^2}{2bc}\right) : \left(1 + \frac{b^2 + c^2 - a^2}{2bc}\right) \\
&= \frac{a^2 - (b - c)^2}{(b + c)^2 - a^2} = \frac{(a + b - c)(a - b + c)}{(b + c + a)(b + c - a)} \\
&= \frac{(2p - 2c)(2p - 2b)}{2p(2p - 2a)} = \frac{(p - c)(p - b)}{p(p - a)}
\end{aligned}$$
$$\Rightarrow \operatorname{tg}\frac{A}{2} = \sqrt{\frac{(p - b)(p - c)}{p(p - a)}} \quad \left(\text{vì } \frac{A}{2} \text{ là góc nhọn nên } \operatorname{tg}\frac{A}{2} > 0\right).$$

Sau đây là vài thí dụ áp dụng $(*)$:

### Thí dụ 1
Cho tam giác $ABC$ có $c = \dfrac{1}{2}(a + b)$. Chứng minh:
$$\operatorname{tg}\frac{A}{2} \cdot \operatorname{tg}\frac{B}{2} = \frac{1}{3}.$$

**Chứng minh.** Theo $(*)$, ta có:
$$\begin{aligned}
\operatorname{tg}\frac{A}{2} \cdot \operatorname{tg}\frac{B}{2} = \frac{1}{3}
&\Leftrightarrow \sqrt{\frac{(p - b)(p - c)}{p(p - a)}} \times \sqrt{\frac{(p - a)(p - c)}{p(p - b)}} = \frac{1}{3} \\
&\Leftrightarrow \frac{p - c}{p} = \frac{1}{3} \Leftrightarrow 3p - 3c = p \Leftrightarrow 2p = 3c \\
&\Leftrightarrow a + b + c = 3c \Leftrightarrow a + b = 2c \Leftrightarrow c = \frac{1}{2}(a + b).
\end{aligned}$$

### Thí dụ 2
Xác định hình dạng tam giác $ABC$, biết:
$$(p - b)\operatorname{cotg}\frac{C}{2} = p\operatorname{tg}\frac{B}{2}.$$

**Giải.** Theo $(*)$, từ giả thiết suy ra:
$$(p - b)\sqrt{\frac{p(p - c)}{(p - a)(p - b)}} = p\sqrt{\frac{(p - a)(p - c)}{p(p - b)}}$$
$$\Leftrightarrow \frac{p(p - b)(p - c)}{p - a} = \frac{p(p - a)(p - c)}{p - b}$$
$$\Leftrightarrow (p - b)^2 = (p - a)^2 \Leftrightarrow p - b = p - a \Leftrightarrow a = b \Leftrightarrow \triangle ABC \text{ cân tại } C.$$
*(Chú ý: $p - a = \dfrac{1}{2}(b + c - a) > 0$.)*

### Mở rộng cho tứ giác nội tiếp — Thí dụ 3
Công thức $(*)$ được mở rộng cho tứ giác như sau:

Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$, $AB = a$, $BC = b$, $CD = c$, $DA = d$. Chứng minh:
$$\operatorname{tg}\frac{A}{2} = \sqrt{\frac{(p - a)(p - d)}{(p - b)(p - c)}}$$
với $p = \dfrac{a + b + c + d}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/239/figures/fig-05-tu-giac-noi-tiep.svg' | relative_url }}" alt="Tứ giác nội tiếp ABCD với các cạnh a, b, c, d và đường chéo BD">
  <figcaption>Tứ giác nội tiếp ABCD</figcaption>
</figure>

**Giải.** Vì $ABCD$ là tứ giác nội tiếp nên $\widehat{A} + \widehat{C} = 180^\circ \Rightarrow \cos A = -\cos C$.

Áp dụng định lí hàm số côsin cho hai tam giác $ABD$ và $BCD$, ta có:
$$\begin{cases} BD^2 = a^2 + d^2 - 2ad\cos A \\ BD^2 = b^2 + c^2 - 2bc\cos C = b^2 + c^2 + 2bc\cos A \end{cases}$$
nên $a^2 + d^2 - 2ad\cos A = b^2 + c^2 + 2bc\cos A$
$$\Rightarrow \cos A = \frac{a^2 + d^2 - b^2 - c^2}{2(ad + bc)} \tag{**}$$

Thay $(**)$ vào công thức $\operatorname{tg}^2\dfrac{A}{2} = \dfrac{1 - \cos A}{1 + \cos A}$, ta có điều phải chứng minh.

---

### Bài tập áp dụng

Bây giờ, các bạn hãy áp dụng các kết quả trên để giải các bài toán sau:

1. **Bài 1:** Chứng minh rằng trong tam giác $ABC$, ta có:
   $$\operatorname{tg}\frac{A}{2}\cdot\operatorname{tg}\frac{B}{2} + \operatorname{tg}\frac{B}{2}\cdot\operatorname{tg}\frac{C}{2} + \operatorname{tg}\frac{C}{2}\cdot\operatorname{tg}\frac{A}{2} = 1.$$
2. **Bài 2:** Xác định hình dạng tam giác $ABC$, biết rằng:
   $$\operatorname{tg}^2\frac{A}{2} + \operatorname{tg}^2\frac{B}{2} + \operatorname{tg}^2\frac{C}{2} = 1.$$
3. **Bài 3:** Xác định hình dạng tam giác $ABC$ biết rằng:
   $$S = \frac{1}{4}(a - b + c)(a + b - c).$$
   *(Đề 38, Bộ đề tuyển sinh)*
4. **Bài 4:** Xác định hình dạng tam giác $ABC$, biết rằng:
   $$r_a = r + r_b + r_c.$$
5. **Bài 5:** Chứng minh công thức tính diện tích của tứ giác nội tiếp:
   $$S = \sqrt{(p - a)(p - b)(p - c)(p - d)}$$
   *(xem kí hiệu ở Thí dụ 3)*.
6. **Bài 6:** Cho $\triangle ABC$ ($AB < AC$). $AD$ là phân giác trong và $AM$ là trung tuyến của tam giác đó. Chứng minh:
   $$\operatorname{tg}\widehat{DAM} = \operatorname{tg}^2\frac{A}{2} \cdot \operatorname{tg}\frac{B - C}{2}.$$
   *(Đề thi vào Đại học khối A, 1986)*
