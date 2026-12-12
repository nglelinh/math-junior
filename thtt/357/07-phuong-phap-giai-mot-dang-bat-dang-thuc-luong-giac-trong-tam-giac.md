---
layout: thtt_article
title: "Phương pháp giải một dạng bất đẳng thức lượng giác trong tam giác"
slug: "07-phuong-phap-giai-mot-dang-bat-dang-thuc-luong-giac-trong-tam-giac"
section: "Phương pháp giải toán"
author: "Nguyễn Lái (GV THPT Lương Văn Chánh, Phú Yên)"
issue: 357
month: "03"
year: 2007
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/357/07-phuong-phap-giai-mot-dang-bat-dang-thuc-luong-giac-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Giả sử $f(A, B, C)$ là biểu thức chứa các hàm số lượng giác của các góc trong tam giác $ABC$.

Giả sử các góc $A, B, C$ thỏa mãn hai điều kiện:

1) $f(A) + f(B) \ge 2f\left(\dfrac{A+B}{2}\right)$ hoặc $f(A)\cdot f(B) \ge f^2\left(\dfrac{A+B}{2}\right)$ *(1)*, đẳng thức xảy ra khi và chỉ khi $A = B$;

2) $f(C) + f\left(\dfrac{\pi}{3}\right) \ge 2f\left(\dfrac{C + \frac{\pi}{3}}{2}\right)$ hoặc $f(C)\cdot f\left(\dfrac{\pi}{3}\right) \ge f^2\left(\dfrac{C + \frac{\pi}{3}}{2}\right)$ *(2)*, đẳng thức xảy ra khi và chỉ khi $C = \dfrac{\pi}{3}$.

Khi cộng (hoặc nhân) (1), (2) ta sẽ có BĐT

$$f(A) + f(B) + f(C) \ge 3f\left(\frac{\pi}{3}\right) \qquad (3)$$

hoặc

$$f(A)\cdot f(B)\cdot f(C) \ge f^3\left(\frac{\pi}{3}\right) \qquad (4).$$

Đẳng thức xảy ra khi và chỉ khi $A = B = C$. Tương tự ta cũng có bất đẳng thức với chiều ngược lại.

Để minh họa cho phương pháp trên ta xét các bài toán sau đây.

### Thí dụ 1

*Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*

$$\frac{1}{1+\sqrt{\sin A}} + \frac{1}{1+\sqrt{\sin B}} + \frac{1}{1+\sqrt{\sin C}} \ge \frac{3\sqrt{2}}{\sqrt{2} + \sqrt[4]{3}}.$$

**Lời giải.** Ta có

$$\frac{1}{1+\sqrt{\sin A}} + \frac{1}{1+\sqrt{\sin B}} \ge \frac{4}{2 + \sqrt{\sin A} + \sqrt{\sin B}} \ge \frac{4}{2 + \sqrt{2(\sin A + \sin B)}} = \frac{4}{2 + 2\sqrt{\sin\frac{A+B}{2}\cdot\cos\frac{A-B}{2}}} \ge \frac{2}{1 + \sqrt{\sin\frac{A+B}{2}}}$$

$$\Rightarrow \frac{1}{1+\sqrt{\sin A}} + \frac{1}{1+\sqrt{\sin B}} \ge \frac{2}{1 + \sqrt{\sin\frac{A+B}{2}}} \qquad (5)$$

*(có dạng $f(A) + f(B) \ge 2f\left(\dfrac{A+B}{2}\right)$)*.

Tương tự

$$\frac{1}{1+\sqrt{\sin C}} + \frac{1}{1+\sqrt{\sin 60^\circ}} \ge \frac{2}{1 + \sqrt{\sin\frac{C+60^\circ}{2}}} \qquad (6).$$

Cộng theo vế (5) và (6) ta có

$$\frac{1}{1+\sqrt{\sin A}} + \frac{1}{1+\sqrt{\sin B}} + \frac{1}{1+\sqrt{\sin C}} + \frac{1}{1+\sqrt{\sin 60^\circ}} \ge 2\left(\frac{1}{1 + \sqrt{\sin\frac{A+B}{2}}} + \frac{1}{1 + \sqrt{\sin\frac{C+60^\circ}{2}}}\right) \ge \frac{4}{1 + \sqrt{\sin 60^\circ}}.$$

Suy ra

$$\frac{1}{1+\sqrt{\sin A}} + \frac{1}{1+\sqrt{\sin B}} + \frac{1}{1+\sqrt{\sin C}} \ge \frac{3}{1 + \sqrt{\sin 60^\circ}} = \frac{3\sqrt{2}}{\sqrt{2} + \sqrt[4]{3}}.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

### Thí dụ 2

*Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*

$$\left(1 + \frac{1}{\sin A}\right)\left(1 + \frac{1}{\sin B}\right)\left(1 + \frac{1}{\sin C}\right) \ge \left(1 + \frac{2}{\sqrt{3}}\right)^3.$$

**Lời giải.** Ta có

$$\left(1 + \frac{1}{\sin A}\right)\left(1 + \frac{1}{\sin B}\right) = 1 + \frac{1}{\sin A} + \frac{1}{\sin B} + \frac{1}{\sin A\sin B} \ge 1 + \frac{2}{\sqrt{\sin A\sin B}} + \left(\frac{1}{\sqrt{\sin A\sin B}}\right)^2$$

$$= \left(1 + \frac{1}{\sqrt{\sin A\sin B}}\right)^2 = \left(1 + \frac{\sqrt{2}}{\sqrt{\cos(A-B) - \cos(A+B)}}\right)^2 \ge \left(1 + \frac{\sqrt{2}}{\sqrt{1 - \cos(A+B)}}\right)^2 = \left(1 + \frac{1}{\sin\frac{A+B}{2}}\right)^2$$

$$\Rightarrow \left(1 + \frac{1}{\sin A}\right)\left(1 + \frac{1}{\sin B}\right) \ge \left(1 + \frac{1}{\sin\frac{A+B}{2}}\right)^2 \qquad (7)$$

*(có dạng $f(A)\cdot f(B) \ge f^2\left(\dfrac{A+B}{2}\right)$)*.

Tương tự

$$\left(1 + \frac{1}{\sin C}\right)\left(1 + \frac{1}{\sin 60^\circ}\right) \ge \left(1 + \frac{1}{\sin\frac{C+60^\circ}{2}}\right)^2 \qquad (8).$$

Nhân theo vế của (7) và (8) ta có

$$\left(1 + \frac{1}{\sin A}\right)\left(1 + \frac{1}{\sin B}\right)\left(1 + \frac{1}{\sin C}\right)\left(1 + \frac{1}{\sin 60^\circ}\right) \ge \left(\left(1 + \frac{1}{\sin\frac{A+B}{2}}\right)\left(1 + \frac{1}{\sin\frac{C+60^\circ}{2}}\right)\right)^2 \ge \left(1 + \frac{1}{\sin 60^\circ}\right)^4.$$

Suy ra

$$\left(1 + \frac{1}{\sin A}\right)\left(1 + \frac{1}{\sin B}\right)\left(1 + \frac{1}{\sin C}\right) \ge \left(1 + \frac{1}{\sin 60^\circ}\right)^3 = \left(1 + \frac{2}{\sqrt{3}}\right)^3.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

### Thí dụ 3

*Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*

$$\sin^6\frac{A}{2} + \sin^6\frac{B}{2} + \sin^6\frac{C}{2} \ge \frac{3}{64}.$$

**Lời giải.** Trường hợp tam giác $ABC$ tù hoặc vuông. Giả sử $A = \max\{A, B, C\} \ge 90^\circ$, lúc đó $\cos\dfrac{A+B}{2} > 0$ và $\cos\left(\dfrac{C+60^\circ}{2}\right) > 0$. Ta có

$$\frac{\sin^6\frac{A}{2} + \sin^6\frac{B}{2}}{2} \ge \left(\frac{\sin^2\frac{A}{2} + \sin^2\frac{B}{2}}{2}\right)^3 = \frac{1}{8}\left(1 - \frac{\cos A + \cos B}{2}\right)^3 = \frac{1}{8}\left(1 - \cos\frac{A+B}{2}\cos\frac{A-B}{2}\right)^3 \ge \frac{1}{8}\left(1 - \cos\frac{A+B}{2}\right)^3 = \sin^6\frac{A+B}{4}$$

$$\Rightarrow \sin^6\frac{A}{2} + \sin^6\frac{B}{2} \ge 2\sin^6\frac{A+B}{4} \qquad (9)$$

*(có dạng $f(A) + f(B) \ge 2f\left(\dfrac{A+B}{2}\right)$)*.

Tương tự

$$\sin^6\frac{C}{2} + \sin^6\frac{60^\circ}{2} \ge 2\sin^6\frac{C+60^\circ}{4} \qquad (10).$$

Cộng theo vế của (9) và (10) có

$$\sin^6\frac{A}{2} + \sin^6\frac{B}{2} + \sin^6\frac{C}{2} + \sin^6\frac{60^\circ}{2} \ge 2\left(\sin^6\frac{A+B}{4} + \sin^6\frac{C+60^\circ}{4}\right) \ge 4\sin^6\frac{A+B+C+60^\circ}{8} = 4\sin^6\frac{60^\circ}{2}$$

$$\Rightarrow \sin^6\frac{A}{2} + \sin^6\frac{B}{2} + \sin^6\frac{C}{2} \ge 3\sin^6\frac{60^\circ}{2} = \frac{3}{64} \qquad (11).$$

Trường hợp tam giác $ABC$ nhọn, các BĐT (9), (10) và (11) luôn đúng. $\square$

### Thí dụ 4

*Chứng minh rằng với mọi tam giác $ABC$ ta luôn có*

$$(\cos A + \sin A)(\cos B + \sin B)(\cos C + \sin C) \le 2\sqrt{2}\left(\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}\right)^3.$$

**Lời giải.** Ta có

$$(\cos A + \sin A)(\cos B + \sin B)(\cos C + \sin C) = 2\sqrt{2}\cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right)\cos\left(C - \frac{\pi}{4}\right).$$

Nên BĐT đã cho được viết lại dưới dạng

$$\cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right)\cos\left(C - \frac{\pi}{4}\right) \le \left(\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}\right)^3 \qquad (*).$$

- Nếu $\max\{A; B; C\} \ge \dfrac{3\pi}{4}$ thì vế trái của biểu thức (*) không dương nên BĐT đã cho luôn đúng.
- Nếu $\max\{A; B; C\} < \dfrac{3\pi}{4}$ thì $\cos\left(A - \dfrac{\pi}{4}\right) > 0; \cos\left(B - \dfrac{\pi}{4}\right) > 0; \cos\left(C - \dfrac{\pi}{4}\right) > 0$, nên

$$\cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right) = \frac{1}{2}\left[\cos\left(A+B-\frac{\pi}{2}\right) + \cos(A-B)\right] \le \frac{1}{2}\left[1 + \cos\left(A+B-\frac{\pi}{2}\right)\right] \le \cos^2\left(\frac{A+B}{2} - \frac{\pi}{4}\right)$$

$$\Rightarrow \cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right) \le \cos^2\left(\frac{A+B}{2} - \frac{\pi}{4}\right) \qquad (12)$$

*(có dạng $f(A)\cdot f(B) \le f^2\left(\dfrac{A+B}{2}\right)$)*.

Tương tự

$$\cos\left(C - \frac{\pi}{4}\right)\cos\left(\frac{\pi}{3} - \frac{\pi}{4}\right) \le \cos^2\left(\frac{C + \frac{\pi}{3}}{2} - \frac{\pi}{4}\right) \qquad (13).$$

Do đó nhân theo vế của (12) và (13) và tương tự ta có

$$\cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right)\cos\left(C - \frac{\pi}{4}\right)\cos\left(\frac{\pi}{3} - \frac{\pi}{4}\right) \le \left[\cos\left(\frac{A+B}{2} - \frac{\pi}{4}\right)\cos\left(\frac{C + \frac{\pi}{3}}{2} - \frac{\pi}{4}\right)\right]^2 \le \cos^4\left(\frac{\pi}{3} - \frac{\pi}{4}\right)$$

$$\Rightarrow \cos\left(A - \frac{\pi}{4}\right)\cos\left(B - \frac{\pi}{4}\right)\cos\left(C - \frac{\pi}{4}\right) \le \cos^3\left(\frac{\pi}{3} - \frac{\pi}{4}\right) = \left(\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}\right)^3.$$

Do đó

$$(\cos A + \sin A)(\cos B + \sin B)(\cos C + \sin C) \le 2\sqrt{2}\left(\frac{\sqrt{2}}{4} + \frac{\sqrt{6}}{4}\right)^3.$$

Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều. $\square$

## Bài tập tự luyện

Mời các bạn tiếp tục giải các bài toán sau đây theo phương pháp trên. Chứng minh rằng với mọi tam giác $ABC$, ta có:

1) $\tan^3\dfrac{A}{2} + \tan^3\dfrac{B}{2} + \tan^3\dfrac{C}{2} \le \dfrac{1}{\sqrt{3}}$ *(lưu ý: chiều đúng là $\ge \dfrac{1}{\sqrt{3}}$)*;
2) $\dfrac{1}{\sin^n\frac{A}{2}} + \dfrac{1}{\sin^n\frac{B}{2}} + \dfrac{1}{\sin^n\frac{C}{2}} \ge 3\cdot 2^n$ ($n$ là số thực dương);
3) $A\cos\dfrac{A}{4} + B\cos\dfrac{B}{4} + C\cos\dfrac{C}{4} \le \dfrac{\pi\sqrt{2}}{4}(1 + \sqrt{3})$;
4) Nếu tam giác $ABC$ nhọn thì

$$\cos\left(\frac{\pi}{4} - A\right)\cos\left(\frac{\pi}{4} - B\right)\cos\left(\frac{\pi}{4} - C\right) \ge \frac{1}{2\sqrt{2}}(1 + \sqrt{3})^3\cos A\cos B\cos C.$$
