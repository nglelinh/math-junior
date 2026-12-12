---
layout: thtt_article
title: "Phương pháp dồn biến theo đại lượng trung bình trong bất đẳng thức trong tam giác"
slug: "phuong-phap-don-bien-theo-dai-luong-trung-binh-trong-tam-giac"
section: "Phương pháp giải toán"
author: "Phạm Duy Khánh (GV THPT Quỳ Châu, Nghệ An)"
issue: 580
month: 10
year: 2025
magazine_pages: "30–36"
pages: "30–36"
lang: vi
permalink: /thtt/580/phuong-phap-don-bien-theo-dai-luong-trung-binh-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/580/photos/sec-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

## 1. Ý tưởng của phương pháp

Khi gặp bài toán chứng minh bất đẳng thức lượng giác có dạng $$f(A, B, C) \ge 0$$ (hoặc $$f(A, B, C) \le 0$$) với $$A, B, C$$ là ba góc của một tam giác, ta thực hiện hai bước:

1. Xét hiệu $$f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right)$$ và chứng minh hiệu này không âm (hoặc không dương).
2. Chứng minh bất đẳng thức một biến $$f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) \ge 0$$ (hoặc $$\le 0$$).

Từ hai bước trên rút ra kết luận $$f(A, B, C) \ge 0$$ (hoặc $$\le 0$$).

## 2. Các thí dụ

### Thí dụ 1
*Chứng minh rằng với mọi tam giác $$ABC$$ ta có:*

$$(1 - \cos A)(1 - \cos B)(1 - \cos C) \ge \cos A \cos B \cos C.$$

**Lời giải.** Nếu $$\triangle ABC$$ vuông hoặc tù thì vế phải $$\le 0 \le$$ vế trái, bất đẳng thức hiển nhiên đúng. Xét $$\triangle ABC$$ nhọn. Không mất tính tổng quát, giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$\widehat{A} \le 60^\circ \Rightarrow \cos A \ge \frac{1}{2}$$.

Đặt $$f(A, B, C) = (1 - \cos A)(1 - \cos B)(1 - \cos C) - \cos A \cos B \cos C$$. Khi đó:

$$f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = (1 - \cos A)\left(1 - \sin\frac{A}{2}\right)^2 - \cos A \sin^2\frac{A}{2}.$$

Xét hiệu:

$$\begin{aligned}
f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) &= (1 - \cos A)\left(-\cos B - \cos C + 2\sin\frac{A}{2} + \cos B\cos C - \sin^2\frac{A}{2}\right) \\
&\quad {}- \cos A\left(\cos B\cos C - \sin^2\frac{A}{2}\right) \\
&= \frac{1}{2}(1 - \cos A)\cdot 4\sin\frac{A}{2}\left(1 - \cos\frac{B-C}{2}\right) \\
&\quad {}+ \frac{1}{2}\bigl[1 - \cos(B - C)\bigr](2\cos A - 1) \ge 0
\end{aligned}$$

vì $$\cos A \ge \frac{1}{2}$$ và $$1 - \cos\frac{B-C}{2} \ge 0$$. Tiếp theo, ta chứng minh:

$$(1 - \cos A)\left(1 - \sin\frac{A}{2}\right)^2 - \cos A \sin^2\frac{A}{2} \ge 0.$$

Vì $$1 - \cos A = 2\sin^2\frac{A}{2} > 0$$, chia hai vế cho $$\sin^2\frac{A}{2}$$ ta được:

$$2\left(1 - \sin\frac{A}{2}\right)^2 - \cos A \ge 0 \iff 4\sin^2\frac{A}{2} - 4\sin\frac{A}{2} + 1 \ge 0 \iff \left(2\sin\frac{A}{2} - 1\right)^2 \ge 0.$$

Bất đẳng thức được chứng minh. Dấu bằng xảy ra khi và chỉ khi $$\triangle ABC$$ đều.

### Thí dụ 2
*Chứng minh rằng với mọi tam giác $$ABC$$ ta có:*

$$\frac{5}{4} + \frac{1}{6}(\cos A + \cos B + \cos C) \ge \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}.$$

*(Trích đề thi đề nghị Olympic 30-4-2010)*

**Lời giải.** Giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$0 < \sin\frac{A}{2} \le \frac{1}{2}$$ và $$\frac{1}{2} \le \sin\frac{B+C}{4} < \frac{\sqrt{2}}{2}$$.

Đặt $$f(A, B, C) = \frac{5}{4} + \frac{1}{6}(\cos A + \cos B + \cos C) - \sin\frac{A}{2} - \sin\frac{B}{2} - \sin\frac{C}{2}$$. Ta có:

$$\begin{aligned}
f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) &= \frac{1}{3}\sin\frac{A}{2}\left(\cos\frac{B-C}{2} - 1\right) - 2\sin\frac{B+C}{4}\left(\cos\frac{B-C}{4} - 1\right) \\
&= \left(1 - \cos\frac{B-C}{4}\right)\left[2\sin\frac{B+C}{4} - \frac{2}{3}\sin\frac{A}{2}\left(1 + \cos\frac{B-C}{4}\right)\right] \\
&\ge \left(1 - \cos\frac{B-C}{4}\right)\left[1 - \frac{1}{3}\left(1 + \cos\frac{B-C}{4}\right)\right] \\
&= \frac{1}{3}\left(1 - \cos\frac{B-C}{4}\right)\left(2 - \cos\frac{B-C}{4}\right) \ge 0.
\end{aligned}$$

Tiếp theo ta chứng minh $$f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = \frac{5}{4} + \frac{1}{6}\cos A - \frac{2}{3}\sin\frac{A}{2} - 2\sin\frac{B+C}{4} \ge 0$$. Sử dụng $$\sin\frac{A}{2} = \cos\frac{B+C}{2} = 1 - 2\sin^2\frac{B+C}{4}$$ và đặt $$t = \sin\frac{B+C}{4} \in \left[\frac{1}{2}; \frac{\sqrt{2}}{2}\right)$$, bất đẳng thức tương đương với:

$$16t^4 - 32t^2 + 24t - 5 \le 0 \iff (2t - 1)^2(4t^2 + 4t - 5) \le 0.$$

Xét $$g(t) = 4t^2 + 4t - 5$$ trên $$\left[\frac{1}{2}; \frac{\sqrt{2}}{2}\right)$$ có $$g'(t) = 8t + 4 > 0$$, nên $$g(t) < g\!\left(\frac{\sqrt{2}}{2}\right) = 2\sqrt{2} - 3 < 0$$. Do đó bất đẳng thức đúng. Dấu bằng xảy ra khi $$\triangle ABC$$ đều.

### Thí dụ 3
*Chứng minh rằng với mọi tam giác $$ABC$$ ta có:*

$$\frac{\cot A \cot B \cot C}{\sin A \sin B \sin C} \le \frac{8}{27}. \qquad (1)$$

*(TH&TT, số tháng 2 năm 2009)*

**Lời giải.** Ta viết lại $$(1) \iff \frac{\cos A \cos B \cos C}{\sin^2 A \sin^2 B \sin^2 C} \le \frac{8}{27}$$. Nếu $$\triangle ABC$$ vuông hoặc tù thì vế trái $$\le 0$$, bất đẳng thức hiển nhiên đúng. Xét $$\triangle ABC$$ nhọn và giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$\frac{1}{2} \le \cos A < 1$$. Ta cần chứng minh:

$$f(A, B, C) = (1 - \cos^2 A)(1 - \cos^2 B)(1 - \cos^2 C) - \frac{27}{8}\cos A \cos B \cos C \ge 0.$$

Tính hiệu $$f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right)$$ và biến đổi đưa nhân tử chung $$1 - \cos(B - C) \ge 0$$:

$$\begin{aligned}
f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) &= \frac{1}{4}\bigl[1 - \cos(B - C)\bigr]\left[(1 - \cos^2 A)\bigl(-2\cos A - \cos(B - C) - 1\bigr) + \frac{27}{4}\cos A\right] \\
&\ge \frac{1}{4}\bigl[1 - \cos(B - C)\bigr]\left[2(\cos^2 A - 1)(\cos A + 1) + \frac{27}{4}\cos A\right] \\
&= \frac{1}{4}\bigl[1 - \cos(B - C)\bigr]\left(2\cos^3 A + 2\cos^2 A + \frac{19}{4}\cos A - 2\right) \ge 0
\end{aligned}$$

vì $$\frac{1}{2} \le \cos A < 1$$. Tiếp theo ta chứng minh:

$$(1 - \cos^2 A)\left(1 - \sin^2\frac{A}{2}\right)^2 - \frac{27}{8}\cos A \sin^2\frac{A}{2} \ge 0.$$

Đặt $$t = \cos A \in \left[\frac{1}{2}; 1\right)$$, bất đẳng thức tương đương với:

$$4t^4 + 8t^3 - 27t^2 + 19t - 4 \le 0 \iff (2t - 1)^2(t - 1)(t + 4) \le 0,$$

đúng với mọi $$t \in \left[\frac{1}{2}; 1\right)$$. Dấu bằng xảy ra khi và chỉ khi $$\triangle ABC$$ đều.

### Thí dụ 4
*Chứng minh rằng với mọi tam giác $$ABC$$ ta có:*

$$(1 + \cos^2 A)(1 + \cos^2 B)(1 + \cos^2 C) \ge \frac{125}{64}.$$

*(Trích đề thi HSG Quốc gia năm 1992)*

**Lời giải.** Giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$\frac{1}{2} \le \cos A < 1$$. Đặt $$f(A, B, C) = (1 + \cos^2 A)(1 + \cos^2 B)(1 + \cos^2 C) - \frac{125}{64}$$. Biến đổi tương tự Thí dụ 3:

$$\begin{aligned}
f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) &= \frac{1}{4}(1 + \cos^2 A)\bigl[1 - \cos(B - C)\bigr]\bigl[6\cos A - \cos(B - C) - 1\bigr] \\
&\ge \frac{1}{4}(1 + \cos^2 A)\bigl[1 - \cos(B - C)\bigr](3 - 1 - 1) \\
&= \frac{1}{4}(1 + \cos^2 A)\bigl[1 - \cos(B - C)\bigr] \ge 0.
\end{aligned}$$

Cuối cùng ta chứng minh $$f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = (1 + \cos^2 A)\left(1 + \sin^2\frac{A}{2}\right)^2 - \frac{125}{64} \ge 0$$. Đặt $$t = \cos A \in \left[\frac{1}{2}; 1\right)$$:

$$(1 + t^2)(3 - t)^2 \ge \frac{125}{16} \iff 16t^4 - 96t^3 + 160t^2 - 96t + 19 \ge 0 \iff (2t - 1)^2(4t^2 - 20t + 19) \ge 0,$$

hiển nhiên đúng với $$\frac{1}{2} \le t < 1$$ (vì $$4t^2 - 20t + 19 > 4 - 20 + 19 = 3 > 0$$). Dấu bằng xảy ra khi $$\triangle ABC$$ đều.

### Thí dụ 5
*Chứng minh rằng với mọi tam giác $$ABC$$ ta có:*

$$\tan^2\frac{A}{2} + \tan^2\frac{B}{2} + \tan^2\frac{C}{2} + 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \ge 2.$$

**Lời giải.** Giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$0 < \sin\frac{A}{2} \le \frac{1}{2}$$ và $$0 < \cos\frac{B-C}{2} \le 1$$. Đặt $$f(A, B, C) = \tan^2\frac{A}{2} + \tan^2\frac{B}{2} + \tan^2\frac{C}{2} + 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} - 2$$.

Sử dụng $$\tan^2 x = \frac{1}{\cos^2 x} - 1$$ và $$2\cos\frac{B}{2}\cos\frac{C}{2} = \cos\frac{B-C}{2} + \sin\frac{A}{2}$$, sau khi quy đồng và rút nhân tử $$1 - \cos\frac{B-C}{2} \ge 0$$, ta được:

$$f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) \ge \left(1 - \cos\frac{B-C}{2}\right)\frac{\frac{3}{4}\sin^2\frac{B-C}{2} + \frac{5}{8}\sin\frac{A}{2} + \frac{1}{4}\cos\frac{B-C}{2}}{\cos^2\frac{B}{2}\cos^2\frac{C}{2}\left(1 + \sin\frac{A}{2}\right)} \ge 0.$$

Tiếp theo ta chứng minh $$f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = \tan^2\frac{A}{2} + 2\tan^2\frac{B+C}{4} + 8\sin\frac{A}{2}\sin^2\frac{B+C}{4} - 2 \ge 0$$. Thay $$\tan^2\frac{B+C}{4} = \frac{1 - \sin\frac{A}{2}}{1 + \sin\frac{A}{2}}$$ và $$2\sin^2\frac{B+C}{4} = 1 - \sin\frac{A}{2}$$, quy đồng ta thu được:

$$4\sin^4\frac{A}{2} - 4\sin^3\frac{A}{2} + \sin^2\frac{A}{2} \ge 0 \iff \sin^2\frac{A}{2}\left(2\sin\frac{A}{2} - 1\right)^2 \ge 0.$$

Bất đẳng thức được chứng minh. Dấu bằng xảy ra khi $$\triangle ABC$$ đều.

### Thí dụ 6
*Chứng minh rằng với tam giác $$ABC$$ không có góc tù và mỗi góc không nhỏ hơn $$\frac{\pi}{4}$$ ta có:*

$$\cot A + \cot B + \cot C + 3\cot A \cot B \cot C \le 4(2 - \sqrt{2}).$$

*(Trích đề thi đề nghị Olympic 30-4-2011)*

**Lời giải.** Giả sử $$\widehat{A} \le \widehat{B} \le \widehat{C}$$, suy ra $$\frac{\pi}{4} \le \widehat{A} \le \frac{\pi}{3} \Rightarrow 1 \le \tan^2 A \le 3$$, hay $$\sin^2 A \le 3\cos^2 A$$.

Đặt $$f(A, B, C) = \cot A + \cot B + \cot C + 3\cot A \cot B \cot C - 4(2 - \sqrt{2})$$. Ta có:

$$f(A, B, C) - f\!\left(A, \frac{B+C}{2}, \frac{B+C}{2}\right) = \frac{\bigl[1 - \cos(B - C)\bigr](\sin^2 A - 3\cos^2 A)}{2\sin A \sin B \sin C \cos^2\frac{A}{2}} \le 0.$$

Tiếp theo ta chứng minh $$\cot A + 2\tan\frac{A}{2} + 3\cot A \tan^2\frac{A}{2} \le 4(2 - \sqrt{2})$$. Đặt $$t = \tan\frac{A}{2} \in I = \left[\sqrt{2} - 1;\, \frac{1}{\sqrt{3}}\right]$$, bất đẳng thức quy về:

$$g(t) = 3t^4 - 6t^2 + 8(2 - \sqrt{2})t - 1 \ge 0.$$

Ta có $$g'(t) = 12t^3 - 12t + 8(2 - \sqrt{2})$$ và $$g''(t) = 36t^2 - 12 \le 0$$ trên $$I$$, nên $$g'$$ nghịch biến trên $$I$$:

$$g'(t) \ge g'\!\left(\frac{1}{\sqrt{3}}\right) = \frac{8(2\sqrt{3} - \sqrt{6} - 1)}{\sqrt{3}} > 0 \qquad (\forall t \in I).$$

Vậy $$g$$ đồng biến trên $$I$$, suy ra $$g(t) \ge g(\sqrt{2} - 1) = 0$$. Dấu bằng xảy ra khi ba góc của tam giác là hoán vị của $$\left(\frac{\pi}{4};\, \frac{3\pi}{8};\, \frac{3\pi}{8}\right)$$.

## 3. Bài tập áp dụng

Chứng minh rằng với mọi tam giác $$ABC$$ ta có:

1. $$\cos A \cos B \cos C + 8\sqrt{3}\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \ge 24\cos^2\frac{A}{2}\cos^2\frac{B}{2}\cos^2\frac{C}{2} - 1$$. *(TH&TT, số tháng 9 năm 2010)*
2. $$\dfrac{\cos A}{\cos\frac{B}{2}\cos\frac{C}{2}} + \dfrac{\cos B}{\cos\frac{C}{2}\cos\frac{A}{2}} + \dfrac{\cos C}{\cos\frac{A}{2}\cos\frac{B}{2}} \ge 2$$. *(TH&TT, số tháng 8 năm 2010)*
3. $$\dfrac{\cos A \cos B}{\cos\frac{A-B}{2}} + \dfrac{\cos B \cos C}{\cos\frac{B-C}{2}} + \dfrac{\cos C \cos A}{\cos\frac{C-A}{2}} \le \dfrac{3}{4}$$ (với $$\triangle ABC$$ nhọn). *(TH&TT, số tháng 5 năm 2010)*
4. $$\dfrac{2}{3}\left(\cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}\right) \ge \dfrac{1}{\sin A} + \dfrac{1}{\sin B} + \dfrac{1}{\sin C}$$. *(TH&TT, số tháng 3 năm 2016)*
5. $$\cos^2\frac{A-B}{2} + \cos^2\frac{B-C}{2} + \cos^2\frac{C-A}{2} \ge 24\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}$$. *(TH&TT, số tháng 10 năm 2011)*
6. $$3(\cos A + \cos B + \cos C) \ge 2(\sin A \sin B + \sin B \sin C + \sin C \sin A)$$.
7. $$\sin A \sin B + \sin B \sin C + \sin C \sin A \le (\cos A + \cos B + \cos C)^2$$.
8. Cho $$a, b, c$$ là các số thực dương thỏa mãn $$a + b + c = abc$$, chứng minh rằng:

$$\sqrt{(1 + a^2)(1 + b^2)} + \sqrt{(1 + b^2)(1 + c^2)} + \sqrt{(1 + c^2)(1 + a^2)} - \sqrt{(1 + a^2)(1 + b^2)(1 + c^2)} \ge 4.$$

*(TH&TT, số tháng 9 năm 2016)*
