---
layout: thtt_article
title: "5 phương pháp giải cho bài toán chứng minh bất đẳng thức lượng giác"
slug: "04-nam-phuong-phap-giai-bat-dang-thuc-luong-giac"
section: "Diễn đàn dạy học toán"
author: "Phạm Duy Khánh"
issue: 540
month: 6
year: 2022
magazine_pages: "11–15"
pages: "11–15"
lang: vi
permalink: /thtt/540/04-nam-phuong-phap-giai-bat-dang-thuc-luong-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/sec-dien-dan-day-hoc-toan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*PHẠM DUY KHÁNH (GV THPT Quỳ Châu, Nghệ An)*

Trước một bài toán chứng minh bất đẳng thức (BĐT) lượng giác trong tam giác, ta có năm phương pháp giải chính sau đây:

## Năm phương pháp tiếp cận

1. **Cách 1 (Phương pháp tam diện vuông):** Xét tam diện vuông $OABC$ với $OA = a, OB = b, OC = c$. Khi đó $AB = \sqrt{a^2 + b^2}$, $BC = \sqrt{b^2 + c^2}$, $CA = \sqrt{c^2 + a^2}$, và theo định lý côsin cho tam giác nhọn $ABC$:
   $$\cos A = \frac{a^2}{\sqrt{(a^2 + b^2)(a^2 + c^2)}}, \quad \cos B = \frac{b^2}{\sqrt{(b^2 + c^2)(b^2 + a^2)}}, \quad \cos C = \frac{c^2}{\sqrt{(c^2 + a^2)(c^2 + b^2)}}.$$
   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/540/figures/fig-04-tam-dien-vuong.svg' | relative_url }}" alt="Tam diện vuông OABC">
   </figure>
2. **Cách 2 (Đưa về ba cạnh của tam giác):** Dùng $\cos A = \dfrac{b^2 + c^2 - a^2}{2bc}$ và $\sin\dfrac{A}{2} = \sqrt{\dfrac{(a + b - c)(a + c - b)}{4bc}}$ (tương tự cho $B, C$).
3. **Cách 3 (Chứng minh trực tiếp):** Vận dụng thuần túy các công thức và tính chất lượng giác.
4. **Cách 4 (Phương pháp đại số):** Dựa trên các đồng nhất thức $\sum \cos^2 A + 2\cos A\cos B\cos C = 1$ (cho tam giác nhọn) hoặc $\sum \sin^2\dfrac{A}{2} + 2\prod \sin\dfrac{A}{2} = 1$, đặt ẩn phụ dương $a, b, c > 0$:
   $$\cos A = \sqrt{\frac{bc}{(a + b)(a + c)}} \quad \text{hoặc} \quad \sin\frac{A}{2} = \sqrt{\frac{bc}{(a + b)(a + c)}} \quad (\text{tương tự cho } B, C).$$
5. **Cách 5 (Phương pháp dồn biến):** Với $f(A, B, C) \ge 0$, chứng minh $f(A, B, C) \ge f\left(A, \dfrac{B + C}{2}, \dfrac{B + C}{2}\right) \ge 0$.

## Thí dụ minh họa

**Thí dụ 1.** *Chứng minh rằng với mọi tam giác nhọn $ABC$ ta có $1 + \cos A\cos B\cos C \ge \sqrt{3}\sin A\sin B\sin C$.*

- **Cách 1 (Tam diện vuông):** BĐT đưa về $(a^2 + b^2 + c^2) \ge \sqrt{3(a^2b^2 + b^2c^2 + c^2a^2)} \Leftrightarrow a^4 + b^4 + c^4 \ge a^2b^2 + b^2c^2 + c^2a^2$ (đúng theo AM–GM).
- **Cách 2 (Ba cạnh tam giác):** Thay $\cos A, \sin A$ theo $a, b, c$ rồi rút gọn nhân tử dương $(-a^4 - b^4 - c^4 + 2a^2b^2 + 2b^2c^2 + 2c^2a^2)$, BĐT quy về $a^2 + b^2 + c^2 \ge \sqrt{3(-a^4 - b^4 - c^4 + 2a^2b^2 + 2b^2c^2 + 2c^2a^2)} \Leftrightarrow (a^2 - b^2)^2 + (b^2 - c^2)^2 + (c^2 - a^2)^2 \ge 0$.
- **Cách 3 (Trực tiếp):** Chia hai vế cho $\sin A\sin B\sin C$:
  $$\sqrt{(\cot^2 A + 1)(\cot^2 B + 1)(\cot^2 C + 1)} + \cot A\cot B\cot C \ge \sqrt{3}.$$
  Vì $\sum_{\text{cyc}} \cot A\cot B = 1$ nên $\cot^2 A + 1 = (\cot A + \cot B)(\cot A + \cot C)$, vế trái rút gọn thành $\cot A + \cot B + \cot C \ge \sqrt{3\sum_{\text{cyc}}\cot A\cot B} = \sqrt{3}$.
- **Cách 4 (Đại số):** Đặt $\cos A = \sqrt{\dfrac{bc}{(a+b)(a+c)}}$ thì $\sin A = \sqrt{\dfrac{a(a+b+c)}{(a+b)(a+c)}}$. BĐT trở thành $ab + bc + ca \ge \sqrt{3abc(a + b + c)} \Leftrightarrow (ab - bc)^2 + (bc - ca)^2 + (ca - ab)^2 \ge 0$.
- **Cách 5 (Dồn biến):** Giả sử $A \ge B \ge C \Rightarrow A \ge \dfrac{\pi}{3}$. Đặt $f(A, B, C) = 1 + \cos A\cos B\cos C - \sqrt{3}\sin A\sin B\sin C$:
  $$f(A, B, C) - f\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = \frac{1}{2}\cos A\big[1 - \cos(B - C)\big](\sqrt{3}\tan A - 1) \ge 0.$$
  Với $t = \tan\dfrac{A}{2}$, $f\left(A, \dfrac{B+C}{2}, \dfrac{B+C}{2}\right) \ge 0 \Leftrightarrow (\sqrt{3}t - 1)^2 \ge 0$.

**Thí dụ 2.** *Chứng minh rằng với mọi tam giác $ABC$ ta có $\sin^2 A + \sin^2 B + \sin^2 C \le 2 + 16\sin^2\dfrac{A}{2}\sin^2\dfrac{B}{2}\sin^2\dfrac{C}{2}$.*

Biến đổi tương đương về $(1 - \cos A)(1 - \cos B)(1 - \cos C) \ge \cos A\cos B\cos C$. Nếu $\triangle ABC$ vuông hoặc tù thì vế phải $\le 0$, BĐT hiển nhiên đúng. Xét $\triangle ABC$ nhọn:
- **Cách 1 (Tam diện vuông):** Dùng $1 - \dfrac{a^2}{\sqrt{(a^2+b^2)(a^2+c^2)}} \ge \dfrac{bc}{\sqrt{(a^2+b^2)(a^2+c^2)}}$, suy ra vế phải $\ge 2 + \dfrac{2a^2b^2c^2}{\prod(a^2+b^2)} = \sum_{\text{cyc}}\dfrac{a^2b^2+b^2c^2+c^2a^2}{(a^2+b^2)(a^2+c^2)}$.
- **Cách 2 (Ba cạnh tam giác):** Quy về $(a^2+b^2-c^2)(b^2+c^2-a^2)(c^2+a^2-b^2) \le (a+b-c)^2(b+c-a)^2(c+a-b)^2$, suy từ $(a^2+b^2-c^2)(b^2+c^2-a^2) \le (a+b-c)^2(b+c-a)^2 \Leftrightarrow (c-a)^2(c^2+a^2-b^2) \ge 0$.
- **Cách 3 (Trực tiếp):** Quy về $\left(\dfrac{1}{\cos A} - 1\right)\left(\dfrac{1}{\cos B} - 1\right)\left(\dfrac{1}{\cos C} - 1\right) \ge 1 \Leftrightarrow \tan A\tan B\tan C \ge \cot\dfrac{A}{2}\cot\dfrac{B}{2}\cot\dfrac{C}{2} \Leftrightarrow \sum \tan A \ge \sum \cot\dfrac{A}{2}$, đúng vì $\tan A + \tan B = \dfrac{2\sin C}{\cos(A - B) - \cos C} \ge 2\cot\dfrac{C}{2}$.
- **Cách 4 (Đại số):** Đặt $\cos A = \sqrt{\dfrac{bc}{(a+b)(a+c)}}$ rồi dùng $1 - \sqrt{\dfrac{bc}{(a+b)(a+c)}} \ge \dfrac{a}{\sqrt{(a+b)(a+c)}}$.
- **Cách 5 (Dồn biến):** Giả sử $A \le B \le C \Rightarrow \cos A \ge \dfrac{1}{2}$, chứng minh $f(A, B, C) - f\left(A, \dfrac{B+C}{2}, \dfrac{B+C}{2}\right) \ge \big[1 - \cos(B - C)\big]\left(\cos A - \dfrac{1}{2}\right) \ge 0$ và $f\left(A, \dfrac{B+C}{2}, \dfrac{B+C}{2}\right) \ge 0 \Leftrightarrow \left(2\sin\dfrac{A}{2} - 1\right)^2 \ge 0$.

## Bài tập

Chứng minh các bất đẳng thức lượng giác sau theo năm phương pháp:
1. $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$.
2. $\sin^2 A + \sin^2 B + \sin^2 C \le \dfrac{9}{4}$.
3. $\dfrac{\cot A\cot B\cot C}{\sin A\sin B\sin C} \le \dfrac{8}{27}$.
4. $\sin A + \sin B + \sin C \ge 12\sqrt{3}\cos A\cos B\cos C$.
5. $\sin^2 A + \sin^2 B + \sin^2 C \le \dfrac{1}{2}(\cos A + \cos B + \cos C) + \dfrac{3}{2}$ ($\triangle ABC$ nhọn).
6. $\sin A\sin B + \sin B\sin C + \sin C\sin A \le \dfrac{3}{2}(\cos A + \cos B + \cos C)$ ($\triangle ABC$ nhọn).
