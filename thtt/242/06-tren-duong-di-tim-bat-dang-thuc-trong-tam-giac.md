---
layout: thtt_article
title: "Trên đường đi tìm \"Bất đẳng thức trong tam giác\""
slug: "06-tren-duong-di-tim-bat-dang-thuc-trong-tam-giac"
section: "Chuyên đề toán học"
author: "Trần Viết Kính (ĐHSP Vinh)"
issue: 242
month: "08"
year: 1997
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/242/06-tren-duong-di-tim-bat-dang-thuc-trong-tam-giac/
---

Trong quá trình học môn lượng giác lớp 11, cũng như trong thời gian ôn thi đại học, chắc hẳn không ai có thể quên hàng loạt bất đẳng thức trong tam giác mà ta đã chứng minh được. Chẳng hạn: với mọi tam giác thì:
$$\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}$$
$$2 < \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le \frac{3\sqrt{3}}{2}$$
$$1 < \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \le \frac{3}{2}$$
$$1 < \cos A + \cos B + \cos C \le \frac{3}{2}$$
$$\sin^2 A + \sin^2 B + \sin^2 C \le \frac{9}{4}$$
$$\sin A \sin B \sin C \le \frac{3\sqrt{3}}{8}$$
$$\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \le \frac{3\sqrt{3}}{8}.$$

Vấn đề đặt ra là: Trong tam giác còn có những bất đẳng thức lượng giác nào nữa?

Một trong nhiều hướng để tìm đó là: Trong các bất đẳng thức đã gặp, gọi vế chứa các biến $A, B, C$ là $f_i(A, B, C)$, $i = \overline{1, n}$. Khi đó xảy ra trường hợp: với $i \neq j$, $f_i$ và $f_j$ có cùng giá trị lớn nhất hoặc cùng giá trị bé nhất, xảy ra khi $A = B = C = \dfrac{\pi}{3}$. Từ đây nảy ra suy nghĩ: hãy so sánh $f_i$ và $f_j$.

Ví dụ:
- $\sin A + \sin B + \sin C$ với $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2}$;
- $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}$ với $\cos A + \cos B + \cos C$;
- $\sin^2 A + \sin^2 B + \sin^2 C$ với $(\cos A + \cos B + \cos C)^2$.

Việc so sánh $f_i$ và $f_j$ trong những điều kiện nhất định xảy ra của $\triangle ABC$ sẽ dẫn đến các bất đẳng thức mới.

Công việc đặt ra ở đây là: sẽ đặt vào ô vuông trong kí hiệu $f_i\ \square\ f_j$ dấu quan hệ thứ tự "$\le$" hay "$\ge$"?

Để làm được điều đó, ta xét một điều kiện "cần" để có dấu quan hệ "$\le$" hay "$\ge$" như sau:

Đặt $C = x$ ($0 < x < \pi$), xét $A = B = \dfrac{\pi - x}{2}$, khi đó $f_i = f_i(x)$, $f_j = f_j(x)$.

Xét hàm $y = f_i(x) - f_j(x)$, ở đây $y = 0$ khi $x = \dfrac{\pi}{3}$. Bằng quy tắc khảo sát hàm số, hoặc bằng việc chứng minh bất đẳng thức, ta tìm được $y \le 0$ hoặc $y \ge 0$. Khi đó ta sẽ cho được dấu bất đẳng thức thích hợp. Tất nhiên, việc tìm ra dấu "$\le$" hoặc "$\ge$" cũng mới chỉ là dự đoán, để khẳng định, ta phải tìm ra chứng minh tính đúng đắn của bất đẳng thức, đôi khi để xảy ra bất đẳng thức, còn phải bổ sung thêm một số điều kiện cần thiết (chẳng hạn: tam giác không tù, tam giác nhọn).

### Ví dụ

So sánh $\sin^2 A + \sin^2 B + \sin^2 C$ với $(\cos A + \cos B + \cos C)^2$, gọi biểu thức thứ nhất, thứ hai là $f_1$ và $f_2$. Chúng ta đã có kết quả $f_1, f_2$ đều có giá trị lớn nhất bằng $\dfrac{9}{4}$ đạt được khi $A = B = C = \dfrac{\pi}{3}$.

Khi đó:
$$f_1 = 2\sin^2\frac{\pi - x}{2} + \sin^2 x, \qquad f_2 = \left(2\cos\frac{\pi - x}{2} + \cos x\right)^2,$$
$$y = f_1 - f_2 = 2\sin^2\frac{\pi - x}{2} + \sin^2 x - \left(2\cos\frac{\pi - x}{2} + \cos x\right)^2,$$
$$y' = -3\sin x + 2\sin 2x + \cos\frac{x}{2} - 3\cos\frac{3x}{2},$$
$$y'' = -3\cos x + 4\cos 2x - \frac{1}{2}\sin\frac{x}{2} + \frac{9}{2}\sin\frac{3x}{2}.$$
Với $x = \dfrac{\pi}{3}$: $y' = 0$, $y'' = \dfrac{3}{4} > 0$, $y = 0 \Rightarrow$ dự đoán $y \ge 0$. Tức là:
$$\sin^2 A + \sin^2 B + \sin^2 C \ge (\cos A + \cos B + \cos C)^2 \quad (*).$$
Vì $0 < \dfrac{\pi}{3} < \dfrac{\pi}{2} < \pi$:
- Khi $x \to 0$: $y' \to -2 < 0$, $y \to 1 > 0$.
- Khi $x \to \dfrac{\pi}{2}$: $y' \to 2\sqrt{2} - 3 < 0$, $y \to 2 - \sqrt{2} > 0$.
- Khi $x \to \pi$: $y' \to 0$, $y \to -1 < 0$.

Nên bất đẳng thức $(*)$ chỉ xét với các tam giác không tù.

Thật vậy:
$$(*) \Leftrightarrow \sin^2 A + \sin^2 B + \sin^2 C \ge (\cos A + \cos B + \cos C)^2$$
$$\Leftrightarrow -(\cos 2A + \cos 2B + \cos 2C) - 2\cos A\cos B - 2\cos B\cos C - 2\cos C\cos A \ge 0$$
$$\Leftrightarrow 1 + 4\cos A\cos B\cos C + \cos C - \cos(A - B) - 2\cos B\cos C - 2\cos C\cos A \ge 0.$$
Trong $\triangle ABC$ bao giờ cũng chọn được $2$ góc cùng lớn hơn, hoặc cùng bé hơn $60^\circ$, giả sử là $A, B$, biến đổi:
$$(*) \Leftrightarrow [1 - \cos(A - B)] + \cos C(1 - 2\cos A)(1 - 2\cos B) \ge 0.$$
Vì $\triangle ABC$ không tù, bất đẳng thức trên hiển nhiên đúng.

Vậy ta có: $\forall \triangle ABC$ không tù thì
$$\sin^2 A + \sin^2 B + \sin^2 C \ge (\cos A + \cos B + \cos C)^2,$$
dấu "$=$" xảy ra khi và chỉ khi $\triangle ABC$ vuông cân hoặc là tam giác đều.

### Một loạt bất đẳng thức lượng giác mới trong tam giác

Bằng con đường đó, chúng ta sẽ tìm ra được một loạt bất đẳng thức lượng giác trong tam giác. Chứng minh rằng:

1. $\sin^2 A + \sin^2 B + \sin^2 C \ge 2\sqrt{3}\sin A\sin B\sin C \quad \forall \triangle ABC$
2. $\sin^2 A + \sin^2 B + \sin^2 C \ge 2\sqrt{3}\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} \quad \forall \triangle ABC$
3. $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \ge \cos A\cos B\cos C \quad \forall \triangle ABC$
4. $8\sin^2\dfrac{A}{2}\sin^2\dfrac{B}{2}\sin^2\dfrac{C}{2} \ge \cos A\cos B\cos C \quad \forall \triangle ABC$
5. $\cos^2\dfrac{A}{2} + \cos^2\dfrac{B}{2} + \cos^2\dfrac{C}{2} \ge \left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right)^2 \quad \forall \triangle ABC$
6. $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \ge \sqrt{3}\left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right) \quad \forall \triangle ABC$
7. $\cot A + \cot B + \cot C \ge \tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2} \quad \forall \triangle ABC \text{ nhọn}$
8. $\cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} \ge 3\left(\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2}\right) \quad \forall \triangle ABC$
9. $\tan A + \tan B + \tan C \ge 3\left(\tan\dfrac{A}{2} + \tan\dfrac{B}{2} + \tan\dfrac{C}{2}\right) \quad \forall \triangle ABC \text{ nhọn}$
10. $\tan A + \tan B + \tan C \ge \cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} \quad \forall \triangle ABC \text{ nhọn}$.
