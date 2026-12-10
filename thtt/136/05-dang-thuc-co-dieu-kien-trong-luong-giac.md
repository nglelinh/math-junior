---
layout: thtt_article
title: "Đẳng thức có điều kiện trong lượng giác"
slug: "05-dang-thuc-co-dieu-kien-trong-luong-giac"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Đức Thuần"
issue: 136
month: "3–4"
year: 1984
magazine_pages: "10–12"
lang: vi
permalink: /thtt/136/05-dang-thuc-co-dieu-kien-trong-luong-giac/
---

Ta gọi *đẳng thức có điều kiện trong lượng giác* là những đẳng thức giữa các hàm số lượng giác được thỏa mãn với tất cả những giá trị thừa nhận được của đối số đồng thời chịu điều kiện ràng buộc nào đó. Chẳng hạn, $\operatorname{cotg} a + \operatorname{cotg} b + \operatorname{cotg} c = \operatorname{cotg} a \operatorname{cotg} b \operatorname{cotg} c$ với $a + b + c = 90^\circ$. Ta thường gặp những dạng bài tập sau:

1. *Cho trước sự liên hệ giữa đối số và đòi hỏi phải xác định sự liên hệ giữa hàm số lượng giác của các đối số đó.*
2. *Cho trước một sự liên hệ giữa hàm số lượng giác của đối số và đòi hỏi tìm những sự liên hệ khác giữa hàm số lượng giác của tất cả các đối số đó.*
3. *Cho trước sự liên hệ giữa hàm số lượng giác của đối số và tìm sự liên hệ giữa chính những đối số đó, v.v...*

---

**Ví dụ 1.** *Chứng minh rằng nếu $(a + b) = \pi/4$ thì*

$$(1 + \operatorname{tg} a)(1 + \operatorname{tg} b) = 2.$$

*Giải.* Để cho vế trái của đẳng thức cần chứng minh có nghĩa thì $a, b \neq \pi/2 + k\pi$. Vì $(a + b) = \pi/4$, nên ta có:

$$\begin{aligned}
\operatorname{tg}(a + b) = 1 &\iff (\operatorname{tg} a + \operatorname{tg} b)/(1 - \operatorname{tg} a \operatorname{tg} b) = 1 \\
&\Rightarrow \operatorname{tg} a + \operatorname{tg} b + \operatorname{tg} a \operatorname{tg} b = 1 \\
&\Rightarrow (1 + \operatorname{tg} a)(1 + \operatorname{tg} b) = 2.
\end{aligned}$$

---

**Ví dụ 2.** *Chứng minh rằng nếu $\sin a = m\sin b$ và $\operatorname{tg} a = n\operatorname{tg} b$ thì một giá trị của $\cos a$ sẽ là*

$$\sqrt{(m^2 - 1) : (n^2 - 1)}.$$

*Giải.* Chia vế với vế các đẳng thức đã cho ta có:

$$\cos a = (m/n)\cos b.$$

Do đó, ta có:

$$\sin b = \sin a / m, \qquad \cos b = n\cos a / m,$$

$$\sin^2 b + \cos^2 b = \sin^2 a / m^2 + n^2 \cos^2 a / m^2.$$

Suy ra

$$\begin{aligned}
m^2 &= 1 - \cos^2 a + n^2 \cos^2 a \\
m^2 - 1 &= (n^2 - 1)\cos^2 a \\
\cos^2 a &= (m^2 - 1) : (n^2 - 1).
\end{aligned}$$

Do đó, một trong các giá trị của $\cos a$ là $\sqrt{(m^2 - 1) : (n^2 - 1)}$.

---

**Ví dụ 3.** *Thành lập hệ thức giữa ba góc nhọn $a, b, c$ biết rằng:*

$$\operatorname{cotg} a \operatorname{cotg} b + \operatorname{cotg} a \operatorname{cotg} c + \operatorname{cotg} b \operatorname{cotg} c = 1.$$

*Giải.* Nhân cả hai vế đẳng thức đã cho với $\operatorname{tg} a \operatorname{tg} b \operatorname{tg} c \neq 0$, ta có:

$$\begin{aligned}
\operatorname{tg} c + \operatorname{tg} b + \operatorname{tg} a &= \operatorname{tg} a \operatorname{tg} b \operatorname{tg} c \\
\Rightarrow \operatorname{tg} c + \operatorname{tg} b &= \operatorname{tg} a (\operatorname{tg} b \operatorname{tg} c - 1) \\
\Rightarrow -\operatorname{tg} a &= (\operatorname{tg} c + \operatorname{tg} b) : (1 - \operatorname{tg} b \operatorname{tg} c) \\
\Rightarrow \operatorname{tg}(-a) &= \operatorname{tg}(b + c) \\
\Rightarrow a + b + c &= k\pi.
\end{aligned}$$

Nhưng vì $a, b, c$ là $3$ góc nhọn nên $0 < a + b + c < 3\pi/2$, và ta có $a + b + c = \pi$.

---

Sau đây, ta nêu ra một số ví dụ về một loại đẳng thức điều kiện đặc biệt trong lượng giác. Ta gọi cho gọn loại đẳng thức đó là *đẳng thức trong tam giác*. Đó là những đẳng thức giữa các phần tử hoặc các hàm số lượng giác của góc trong tam giác.

**Ví dụ 4.** *Chứng minh rằng nếu $A, B, C$ là ba góc trong một tam giác thỏa mãn điều kiện $\sin(A/2)\sin(B/2)\sin(C/2) = 1/8$ thì $A = B = C = 60^\circ$.*

*Giải.* Ta có từ đẳng thức đã cho:

$$\frac{1}{2}\left(\cos\frac{A - B}{2} - \cos\frac{A + B}{2}\right) \sin\frac{C}{2} = \frac{1}{8},$$

$$\left(\cos\frac{A - B}{2} - \sin\frac{C}{2}\right)\sin\frac{C}{2} = \frac{1}{4}.$$

Đặt $t = \sin(C/2)$, ta có phương trình bậc hai đối với $t$:

$$t^2 - \cos\frac{A - B}{2}\,t + \frac{1}{4} = 0,$$

$$\Delta = \cos^2\frac{A - B}{2} - 1.$$

Vì $\left|\cos\dfrac{A - B}{2}\right| \le 1$ nên $\Delta \le 0$.

Để cho phương trình bậc hai có nghiệm thì $\Delta = 0$ tức là $\cos\dfrac{A - B}{2} = 1$ ($\cos\dfrac{A - B}{2} \neq -1$ vì nếu bằng $-1$ thì $A - B = 2\pi$. Điều này không thể có, vì $A$ và $B$ là góc của một tam giác).

Khi đó, ta có: $t^2 - t + 1/4 = 0$ tức $(t - 1/2)^2 = 0$.

Vậy:

$$t = \sin(C/2) = 1/2 \implies C = \pi/3.$$

Vì $\cos\dfrac{A - B}{2} = 1$ nên $\dfrac{A - B}{2} = 0$, tức $A = B$.

Như vậy, tam giác $ABC$ là tam giác cân và có một góc bằng $\pi/3$ nên nó là tam giác đều.

---

**Ví dụ 5.** *Chứng minh rằng, một tam giác $ABC$ là đều khi và chỉ khi:*

$$a(1 - 2\cos A) + b(1 - 2\cos B) + c(1 - 2\cos C) = 0. \tag{1}$$

*Giải.* *Điều kiện đủ:* Nếu tam giác $ABC$ là đều thì $\cos A = \cos B = \cos C = \cos(\pi/3) = 1/2$ và ta có $(1)$.

*Điều kiện cần:* Giả sử có $(1)$.

Thay $a = 2R\sin A,\; b = 2R\sin B,\; c = 2R\sin C$, ta có:

$$\sin A(1 - 2\cos A) + \sin B(1 - 2\cos B) + \sin C(1 - 2\cos C) = 0.$$

Khai triển và vận dụng công thức $\sin 2X = 2\sin X \cos X$, ta có:

$$(\sin A + \sin B + \sin C) - (\sin 2A + \sin 2B + \sin 2C) = 0. \tag{2}$$

Ta biến đổi $\sin A + \sin B + \sin C$:

$$\begin{aligned}
\sin A + \sin B + \sin C &= \sin A + \sin B + \sin(A + B) \\
&= 2\sin\frac{A + B}{2}\cos\frac{A - B}{2} + 2\cos\frac{A + B}{2}\sin\frac{A + B}{2} \\
&= 4\sin\frac{A + B}{2}\cos\frac{A}{2}\cos\frac{B}{2} \\
&= 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.
\end{aligned}$$

Ta biến đổi $\sin 2A + \sin 2B + \sin 2C$:

$$\begin{aligned}
\sin 2A + \sin 2B + \sin 2C &= 2\sin A\cos A + 2\sin(B + C)\cos(B - C) \\
&= 2\sin A\cos A + 2\sin A\cos(B - C) \\
&= 2\sin A\bigl[\cos A + \cos(B - C)\bigr] \\
&= 2\sin A\bigl[-\cos(B + C) + \cos(B - C)\bigr] \\
&= 2\sin A \cdot 2\sin B\sin C = 4\sin A\sin B\sin C \\
&= 32\sin\frac{A}{2}\cos\frac{A}{2}\sin\frac{B}{2}\cos\frac{B}{2}\sin\frac{C}{2}\cos\frac{C}{2}.
\end{aligned}$$

Do đó $(2)$ tương đương với:

$$4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}\left(1 - 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}\right) = 0.$$

Ta thấy rằng $4\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} \neq 0$ vì nếu bằng không thì chẳng hạn $\cos(A/2) = 0$, khi đó $A = \pi$. Điều này không thể xảy ra vì $A$ là một góc của tam giác. Như vậy, ta chỉ có:

$$1 - 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = 0 \implies \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \frac{1}{8}.$$

Do đó, theo chứng minh trong ví dụ 4, ta kết luận rằng tam giác $ABC$ là đều.

---

**Ví dụ 6.** *Chứng minh rằng, nếu các số đo các cạnh một tam giác là ba số hạng liên tiếp của một cấp số cộng thì góc đối diện với cạnh có số đo là số hạng ở giữa không lớn hơn $60^\circ$.*

*Giải.* Ta gọi ba cạnh của tam giác là $a,\; a + d,\; a + 2d$ ($d \ge 0$) và góc đối diện với cạnh $(a + d)$ là $B$. Theo định lý hàm số côsin, ta có:

$$(a + d)^2 = a^2 + (a + 2d)^2 - 2a(a + 2d)\cos B$$

$$a^2 + 2ad + d^2 = a^2 + a^2 + 4d^2 + 4ad - 2(a^2 + 2ad)\cos B$$

$$\cos B = \frac{1}{2} \cdot \frac{a^2 + 2ad + 3d^2}{a^2 + 2ad}.$$

Vì $\dfrac{a^2 + 2ad + 3d^2}{a^2 + 2ad} \ge 1$ nên $\cos B \ge 1/2$.

Do đó: $\cos B \ge \cos 60^\circ$. Suy ra $B \le 60^\circ$.

---

**Ví dụ 7.** *Chứng minh rằng, đối với một tam giác, nếu tổng các nghịch đảo số đo của hai cạnh bằng nghịch đảo số đo đường phân giác của góc xen giữa hai cạnh trên thì góc xen giữa đó bằng $120^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/136/figures/fig-05-h8.svg' | relative_url }}" alt="Hình 8: Tam giác ABC với đường phân giác AD = f của góc A">
  <figcaption>Hình 8</figcaption>
</figure>

*Giải.* Ta có:

$$\operatorname{dt} ABC = \operatorname{dt} BAD + \operatorname{dt} DAC$$

$$\frac{1}{2}bc\sin A = \frac{1}{2}cf\sin\frac{A}{2} + \frac{1}{2}bf\sin\frac{A}{2}$$

$$2bc\sin\frac{A}{2}\cos\frac{A}{2} = (b + c)f\sin\frac{A}{2}$$

$$2bc\cos\frac{A}{2} = (b + c)f$$

$$\frac{b + c}{bc} = \frac{2\cos(A/2)}{f}.$$

Nếu $1/b + 1/c = 1/f$ thì $2\cos\dfrac{A}{2} = 1 \implies \cos\dfrac{A}{2} = \dfrac{1}{2}$.

Do đó $A/2 = 60^\circ$ tức $A = 120^\circ$.

---

## Bài tập

1. Chứng minh rằng nếu $a + b + c = \pi/2$ thì ta có các đẳng thức:
   1) $\operatorname{cotg} a \operatorname{cotg} b \operatorname{cotg} c = \operatorname{cotg} a + \operatorname{cotg} b + \operatorname{cotg} c$
   2) $\cos^2 a + \cos^2 b + \cos^2 c = 2\cos a \cos b \cos c$ *(lưu ý: với $a+b+c = \pi/2$ đúng ra là $\sin^2 a + \sin^2 b + \sin^2 c = 1 - 2\sin a \sin b \sin c$, còn bản in ghi nguyên văn như trên)*.

2. Chứng minh rằng nếu $\operatorname{tg} a = 2\operatorname{tg} b$ thì $\sin(a + b) = 3\sin(a - b)$.

3. Biết rằng $\sin(2a + b) = 2\sin b,\; \cos a \neq 0,\; \cos(a + b) \neq 0$, hãy tìm sự liên hệ giữa $\operatorname{tg}(a + b)$ và $\operatorname{tg} a$.

4. Hãy chứng minh rằng nếu $\operatorname{tg} x = \dfrac{\sin a \sin b}{\cos a + \cos b}$ thì có một giá trị của $\operatorname{tg}(x/2)$ là $\operatorname{tg}(a/2)\operatorname{tg}(b/2)$.

5. Thành lập các hệ thức giữa ba góc nhọn $a, b, c$, biết rằng:
   1) $\sin^2 a + \sin^2 b - \sin^2 c = 2\sin a \sin b \sin c$,
   2) $\operatorname{tg}(a + b)\sin c = \cos c$.

6. Tìm sự liên hệ giữa các góc $a$ và $b$, biết rằng $\sin(a - b) = \sin^2 a - \sin^2 b$.

7. Chứng minh rằng tam giác $ABC$ là cân khi ta có một trong các hệ thức sau đây:
   1) $\sin C / \sin B = 2\cos A$,
   2) $2\sin A \sin B / \sin C = \operatorname{cotg}(C/2)$,
   3) $\sin(A/2)\cos^3(B/2) = \sin(B/2)\cos^3(A/2)$.

8. Chứng minh rằng tam giác $ABC$ là vuông khi ta có một trong các hệ thức sau đây:
   1) $\cos^2 A + \cos^2 B + \cos^2 C = 1$,
   2) $\sin^2 A + \sin^2 B + \sin^2 C = 2$,
   3) $\sin 4A + \sin 4B + \sin 4C = 0$,
   4) $\cos 2A + \cos 2B + \cos 2C = -1$.

9. Chứng minh rằng điều kiện cần và đủ để $\triangle ABC$ vuông tại $A$ là một trong các điều kiện sau đây:
   1) $\operatorname{tg}(A/2) = (\sin B + \sin C) : (\cos B + \cos C)$,
   2) $\cos 2A + \cos 2B + \cos 2C = -1$,
   3) $\sin A = (\sin B + \sin C) : (\cos B + \cos C)$,
   4) $\sin^2 A = \sin^2 B + \sin^2 C$.

10. Chứng minh rằng điều kiện cần và đủ cho tam giác $ABC$ có một góc bằng $60^\circ$ là:

$$\sin 3A + \sin 3B + \sin 3C = 0.$$

11. Tam giác $ABC$ là đều khi và chỉ khi

$$\begin{cases}
\sin B + \sin C = 2\sin A \\
\operatorname{tg} B + \operatorname{tg} C = 2\operatorname{tg} A.
\end{cases}$$

12. Trong mọi $\triangle ABC$, ta có:
    1) $a^2 \sin 2B + b^2 \sin 2A = 4S$ ($S$ là diện tích tam giác),
    2) $bc\cos A - ac\cos B = b^2 - a^2$.

13. Chứng minh rằng $\triangle ABC$ là vuông tại $A$ khi

$$c\cos 2B + b\sin 2B = c.$$
