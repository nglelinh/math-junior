---
layout: thtt_article
title: "Phương pháp hệ số bất định trong một số bài toán tam giác lượng"
slug: "08-phuong-phap-he-so-bat-dinh-trong-mot-so-bai-toan-tam-giac-luong"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Nguyễn Mạnh Hùng (Khoa CNTT, ĐH Thủy Lợi, Hà Nội)"
issue: 315
month: "09"
year: 2003
magazine_pages: "tr. 8–9, tiếp tr. 2"
pages: "tr. 8–9, tiếp tr. 2"
lang: vi
permalink: /thtt/315/08-phuong-phap-he-so-bat-dinh-trong-mot-so-bai-toan-tam-giac-luong/
---

Trong các bài toán về tam giác lượng người ta thường yêu cầu chứng minh hoặc thiết lập các mối quan hệ về các hàm số lượng giác của các góc trong tam giác từ một mối quan hệ đã biết.

**Ví dụ 1.** *Chứng minh rằng trong tam giác $ABC$ nếu $\cot A, \cot C, \cot B$ lập thành cấp số cộng thì $a^2, c^2, b^2$ cũng lập thành cấp số cộng theo thứ tự.* *(Đề thi tuyển sinh ĐH Thương mại Hà Nội 2000)*

Nói cách khác: Nếu trong tam giác $ABC$ có $\cot C - \cot A = \cot B - \cot C \Leftrightarrow \cot A + \cot B = 2\cot C$ thì $c^2 - a^2 = b^2 - c^2 \Leftrightarrow a^2 + b^2 = 2c^2$, tức là $\sin^2 A + \sin^2 B = 2\sin^2 C$.

Cách giải thông thường là dùng công thức cộng cotang rồi biến đổi tương đương. Nhưng trong VD1 nếu thay giả thiết $\cot A + \cot B - 2\cot C = 0$ bằng $m\cot A + n\cot B + p\cot C = 0$ với các hệ số $m, n, p$ nào đó thì việc dùng công thức cộng cotang sẽ rất khó khăn.

Bài viết này trình bày phương pháp sử dụng hệ số bất định và sử dụng một số hệ thức lượng giác tương ứng để chuyển từ một hệ thức lượng giác này thành hệ thức lượng giác mới.

Ta kí hiệu $\mathscr{H}(x, y, z)$, $\mathscr{K}(x, y, z), \dots$ là các biểu thức của các biến $x, y, z$ thì dạng tổng quát của ví dụ 1 là yêu cầu biến đổi biểu thức $\mathscr{H}(\cot A, \cot B, \cot C)$ thành $\mathscr{K}(\sin^2 A, \sin^2 B, \sin^2 C)$ hoặc $\mathscr{K}(a^2, b^2, c^2)$.

Ta cần một bổ đề để xác định các hệ số của các biến.

**Bổ đề.** Nếu có
$$m\alpha + n\beta + p\gamma = x(\alpha + \beta) + y(\beta + \gamma) + z(\gamma + \alpha),$$
trong đó $m, n, p, x, y, z$ là các hệ số của các biến $\alpha, \beta, \gamma$ thì $2x = m + n - p$, $2y = n + p - m$, $2z = p + m - n$.

*Thực vậy*, từ hệ thức trong bổ đề có
$$\begin{cases} x + z = m \\ x + y = n \\ y + z = p. \end{cases}$$
Cộng theo từng vế của hai trong ba đẳng thức trên rồi trừ theo từng vế với đẳng thức còn lại ta có điều phải chứng minh.

Dưới đây trình bày 4 dạng bài toán biến đổi biểu thức lượng giác.

## Dạng 1. Chuyển từ $\mathscr{H}(\cot A, \cot B, \cot C)$ thành $\mathscr{K}(\sin^2 A, \sin^2 B, \sin^2 C)$

Để biến đổi ta dùng các công thức lượng giác:
$$\cot A + \cot B = \frac{\sin C}{\sin A \sin B} \qquad \text{(1a)}$$
$$\cot A = \frac{b^2 + c^2 - a^2}{4S} \qquad \text{(1b)}$$

*Chứng minh.*
a) $\sin A \sin B (\cot A + \cot B) = \sin B \cos A + \sin A \cos B = \sin(A + B) = \sin(\pi - C) = \sin C$.
b) $\cot A = \dfrac{\cos A}{\sin A} = \dfrac{b^2 + c^2 - a^2}{2bc} \cdot \dfrac{bc}{2S} = \dfrac{b^2 + c^2 - a^2}{4S}$.

**Lời giải VD1.** Đặt
$$\cot A + \cot B - 2\cot C = x(\cot A + \cot B) + y(\cot B + \cot C) + z(\cot C + \cot A).$$
Áp dụng bổ đề được $2x = 1 + 1 - (-2) \Rightarrow x = 2$, $2y = 1 - 2 - 1 \Rightarrow y = -1$, $2z = -2 - 1 - 1 \Rightarrow z = -1$.

Từ đó sử dụng công thức (1a) có:
$$\begin{aligned}
\cot A + \cot B - 2\cot C &= 2(\cot A + \cot B) - (\cot B + \cot C) - (\cot C + \cot A) \\
&= \frac{2\sin C}{\sin A \sin B} - \frac{\sin A}{\sin B \sin C} - \frac{\sin B}{\sin C \sin A} \\
&= \frac{1}{\sin A \sin B \sin C}\left(2\sin^2 C - \sin^2 A - \sin^2 B\right).
\end{aligned}$$
Theo giả thiết $\cot A + \cot B - 2\cot C = 0 \Rightarrow \sin^2 A + \sin^2 B = 2\sin^2 C \Leftrightarrow 4R^2\sin^2 A + 4R^2\sin^2 B = 8R^2\sin^2 C \Leftrightarrow a^2 + b^2 = 2c^2$ (đpcm).

Bạn đọc có thể sử dụng công thức (1b) và biến đổi tương tự trên để giải quyết VD 1.

## Dạng 2. Chuyển từ $\mathscr{H}(\tan A, \tan B, \tan C)$ thành $\mathscr{K}(\sin 2A, \sin 2B, \sin 2C)$

Để biến đổi ta dùng công thức
$$\tan A + \tan B = \frac{\sin C}{\cos A \cos B} \qquad \text{(2)}$$

*Chứng minh.* $\cos A \cos B (\tan A + \tan B) = \sin A \cos B + \sin B \cos A = \sin(A + B) = \sin(\pi - C) = \sin C$.

**Ví dụ 2.** *Tam giác $ABC$ có $2\tan A + 3\tan B - 5\tan C = 0$. Chứng minh rằng $7\sin 2C - \sin 2B \le 3\sqrt{3}$.*

*Lời giải.* Áp dụng phương pháp hệ số bất định và công thức (2) có:
$$\begin{aligned}
0 &= 2\tan A + 3\tan B - 5\tan C \\
&= 5(\tan A + \tan B) - 2(\tan B + \tan C) - 3(\tan C + \tan A) \\
&= \frac{5\sin C}{\cos A \cos B} - \frac{2\sin A}{\cos B \cos C} - \frac{3\sin B}{\cos A \cos C} \\
&\Leftrightarrow 5\sin 2C = 2\sin 2A + 3\sin 2B \\
&\Leftrightarrow 7\sin 2C - \sin 2B = 2(\sin 2A + \sin 2B + \sin 2C) = 8\sin A \sin B \sin C \le 3\sqrt{3}.
\end{aligned}$$

## Dạng 3. Chuyển từ $\mathscr{H}(\cot(A/2), \cot(B/2), \cot(C/2))$ thành $\mathscr{K}(\sin A, \sin B, \sin C)$

Để biến đổi ta dùng công thức
$$\cot(A/2) + \cot(B/2) = \frac{\cos(C/2)}{\sin(A/2)\sin(B/2)} \qquad \text{(3)}$$

*Chứng minh.* $\sin(A/2)\sin(B/2)(\cot(A/2) + \cot(B/2)) = \sin(B/2)\cos(A/2) + \sin(A/2)\cos(B/2) = \sin\dfrac{A+B}{2} = \sin\left(\dfrac{\pi}{2} - \dfrac{C}{2}\right) = \cos\dfrac{C}{2}$.

**Ví dụ 3.** *Tam giác $ABC$ có $2001\cot(A/2) + 2003\cot(B/2) = 2004\cot(C/2)$. Tìm hệ thức giữa ba cạnh của tam giác $ABC$.*

*Lời giải.* Áp dụng phương pháp hệ số bất định và công thức (3) có:
$$\begin{aligned}
0 &= 2001\cot(A/2) + 2003\cot(B/2) - 2004\cot(C/2) \\
&= \frac{3004\cos(C/2)}{\sin(A/2)\sin(B/2)} - \frac{1001\cos(A/2)}{\sin(C/2)\sin(B/2)} - \frac{1003\cos(B/2)}{\sin(A/2)\sin(C/2)} \\
&\Leftrightarrow 3004\sin(C/2)\cos(C/2) - 1001\sin(A/2)\cos(A/2) - 1003\sin(B/2)\cos(B/2) = 0 \\
&\Leftrightarrow 3004 \cdot 2R\sin C = 1001 \cdot 2R\sin A + 1003 \cdot 2R\sin B \\
&\Leftrightarrow 3004c = 1001a + 1003b.
\end{aligned}$$
Từ hệ thức này, định lí hàm số côsin và BĐT Cô-si có thể suy ra góc $C < 81^\circ$.

## Dạng 4. Chuyển từ $\mathscr{H}(\tan(A/2), \tan(B/2), \tan(C/2))$ thành $\mathscr{K}(\cos A, \cos B, \cos C)$

Để biến đổi ta dùng công thức:
$$\tan(A/2) + \tan(B/2) = \frac{\cos(C/2)}{\cos(A/2)\cos(B/2)} \qquad \text{(4)}$$

*Chứng minh.* $\cos(A/2)\cos(B/2)(\tan(A/2) + \tan(B/2)) = \sin(A/2)\cos(B/2) + \sin(B/2)\cos(A/2) = \sin\dfrac{A+B}{2} = \sin\left(\dfrac{\pi}{2} - \dfrac{C}{2}\right) = \cos\dfrac{C}{2}$.

**Ví dụ 4.** *Chứng minh rằng trong tam giác $ABC$ nếu $\tan(A/2), \tan(C/2), \tan(B/2)$ lập thành cấp số cộng thì $\cos A, \cos C, \cos B$ cũng lập thành cấp số cộng theo thứ tự.*

*Lời giải.* Áp dụng phương pháp hệ số bất định và công thức (4) có:
$$\begin{aligned}
0 &= \tan(A/2) + \tan(B/2) - 2\tan(C/2) \\
&= 2(\tan(A/2) + \tan(B/2)) - (\tan(B/2) + \tan(C/2)) - (\tan(C/2) + \tan(A/2)) \\
&= \frac{2\cos(C/2)}{\cos(A/2)\cos(B/2)} - \frac{\cos(A/2)}{\cos(B/2)\cos(C/2)} - \frac{\cos(B/2)}{\cos(A/2)\cos(C/2)} \\
&\Leftrightarrow 2\cos^2(C/2) - \cos^2(A/2) - \cos^2(B/2) = 0 \\
&\Leftrightarrow \cos A + \cos B = 2\cos C.
\end{aligned}$$

## Bài tập

Các bạn hãy vận dụng phương pháp trên để giải một số bài tập sau:

1. Tam giác $ABC$ có $2\tan\dfrac{A}{2} + \sqrt{3}\tan\dfrac{B}{2} = \tan\dfrac{C}{2}$. Chứng minh rằng:
   $$(3 - \sqrt{3})\cos A + (\sqrt{3} - 1)\cos B = 1 + \sqrt{3} + (3 + \sqrt{3})\cos C.$$
2. Tam giác $ABC$ có $\sqrt{2001}\tan\dfrac{A}{2} + \sqrt{2003}\tan\dfrac{C}{2} = \sqrt{2002}\tan\dfrac{B}{2} + \dfrac{1}{\sin A + \sin B + \sin C}$. Tìm mối liên hệ giữa $\cos A, \cos B, \cos C$.
3. Tam giác $ABC$ có $3\cot A + 4\cot B = 7\cot C$.
   a) Chứng minh rằng $3a^2 + 4b^2 = 7c^2$.
   b) Tìm giá trị lớn nhất của góc $C$.
4. Cho tam giác $ABC$ với trọng tâm $G$. Giả sử $\widehat{AGB} + \widehat{ACB} = 180^\circ$. Chứng minh rằng $c^2 \ge ab$.
5. Cho tam giác $ABC$ và một điểm $M$ nằm trong tam giác. Gọi $A_1, B_1, C_1$ là hình chiếu của $M$ lên $BC, CA, AB$. Chứng minh rằng
   $$\cot\widehat{AA_1B} + \cot\widehat{BB_1C} + \cot\widehat{CC_1A} = 0.$$
