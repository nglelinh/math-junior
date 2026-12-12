---
layout: thtt_article
title: "Từ một hệ thức lượng giác cơ bản trong tam giác"
slug: "05-tu-mot-he-thuc-luong-giac-co-ban-trong-tam-giac"
section: "Chuẩn bị thi vào đại học"
author: "Nguyễn Lưu (Giáo viên THPT Năng khiếu Hà Tĩnh)"
issue: 293
month: "11"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/293/05-tu-mot-he-thuc-luong-giac-co-ban-trong-tam-giac/
---

Trong sách giáo khoa Đại số và Giải tích lớp 11 có bài toán (BT) quen thuộc.

**Bài toán 1.** *Cho tam giác $ABC$. Chứng minh rằng:*
$$\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A \cos B \cos C = 1.$$

Chứng minh BT1 dành cho bạn đọc. BT1 có cách phát biểu tương đương:

**Bài toán 2.** *Cho tam giác $ABC$. Chứng minh rằng:*
$$\sin^2 A + \sin^2 B + \sin^2 C = 2 + 2\cos A \cos B \cos C.$$

Từ nhận xét:
- $\triangle ABC$ nhọn $\iff \cos A \cos B \cos C > 0$,
- $\triangle ABC$ vuông $\iff \cos A \cos B \cos C = 0$,
- $\triangle ABC$ tù $\iff \cos A \cos B \cos C < 0$,

và các BT1, BT2 ta đi tới các BT3, BT4 hấp dẫn hơn.

**Bài toán 3.** *Chứng minh rằng:*
- $\triangle ABC$ nhọn $\iff \cos^2 A + \cos^2 B + \cos^2 C < 1$,
- $\triangle ABC$ vuông $\iff \cos^2 A + \cos^2 B + \cos^2 C = 1$,
- $\triangle ABC$ tù $\iff \cos^2 A + \cos^2 B + \cos^2 C > 1$.

*(Ghi chú biên tập: bản in gốc ghi nhầm $> 0$ ở dòng cuối, đúng là $> 1$.)*

**Bài toán 4.** *Chứng minh rằng:*
- $\triangle ABC$ nhọn $\iff \sin^2 A + \sin^2 B + \sin^2 C > 2$,
- $\triangle ABC$ vuông $\iff \sin^2 A + \sin^2 B + \sin^2 C = 2$,
- $\triangle ABC$ tù $\iff \sin^2 A + \sin^2 B + \sin^2 C < 2$.

Từ các bài tập trên có thể phát triển thành những bài toán đặc sắc hơn.

**Bài toán 5.** *Chứng minh rằng:*
a) $\triangle ABC$ nhọn $\iff a + b + c > 4R + 2r$;
b) $\triangle ABC$ vuông $\iff a + b + c = 4R + 2r$;
c) $\triangle ABC$ tù $\iff a + b + c < 4R + 2r$.

Ta kí hiệu $a, b, c$ là độ dài các cạnh $BC, CA, AB$ tương ứng, $R, r$ là độ dài các bán kính các đường tròn ngoại tiếp, nội tiếp tam giác $ABC$.

**Chứng minh.** Ta chỉ chứng minh mệnh đề (a). Các mệnh đề (b), (c) được chứng minh tương tự.

Ta có:
$$a + b + c > 4R + 2r \iff a^2 + b^2 + c^2 + 2(bc + ca + ab) > 16R^2 + 16Rr + 4r^2. \qquad (1)$$

Trong $\triangle ABC$ ta luôn có đẳng thức:
$$bc + ca + ab = p^2 + r^2 + 4Rr \iff 2(bc + ca + ab) = a^2 + b^2 + c^2 + 4r^2 + 16Rr. \qquad (2)$$

Sử dụng (2) ta thấy (1) tương đương với:
$$\begin{aligned}
&2(a^2 + b^2 + c^2) + 4r^2 + 16Rr > 16R^2 + 16Rr + 4r^2 \\
&\iff a^2 + b^2 + c^2 > 8R^2 \\
&\iff \left(\frac{a}{2R}\right)^2 + \left(\frac{b}{2R}\right)^2 + \left(\frac{c}{2R}\right)^2 > 2 \\
&\iff \sin^2 A + \sin^2 B + \sin^2 C > 2. \qquad (3)
\end{aligned}$$

(3) xảy ra $\iff \triangle ABC$ nhọn (theo BT4) (đpcm).

Dựa vào BT5 và đẳng thức quen thuộc $\cos A + \cos B + \cos C = 1 + \dfrac{r}{R}$ ta suy ra BT6.

**Bài toán 6.** *Chứng minh rằng:*
- $\triangle ABC$ nhọn $\iff \sin A + \sin B + \sin C > 1 + \cos A + \cos B + \cos C$;
- $\triangle ABC$ vuông $\iff \sin A + \sin B + \sin C = 1 + \cos A + \cos B + \cos C$;
- $\triangle ABC$ tù $\iff \sin A + \sin B + \sin C < 1 + \cos A + \cos B + \cos C$.

Chứng minh BT6 dưới đây không cần thông qua BT5. Cũng như trên, ta chỉ chứng minh mệnh đề thứ nhất.

Ta có:
$$\begin{aligned}
&\sin A + \sin B + \sin C > 1 + \cos A + \cos B + \cos C \\
&\iff (\sin A - \cos A) + (\sin B - \cos B) + (\sin C - \cos C) > 1 \\
&\iff \sin(A - 45^\circ) + \sin(B - 45^\circ) + \sin(C - 45^\circ) - \sin 45^\circ > 0. \qquad (4)
\end{aligned}$$

Dựa vào hằng đẳng thức quen thuộc:
$$\sin x + \sin y + \sin z - \sin(x + y + z) = 4\sin\frac{y+z}{2}\sin\frac{z+x}{2}\sin\frac{x+y}{2}$$
ta thấy (4) tương đương với:
$$\sin\left(\frac{B+C}{2} - 45^\circ\right)\sin\left(\frac{C+A}{2} - 45^\circ\right)\sin\left(\frac{A+B}{2} - 45^\circ\right) > 0. \qquad (5)$$

Nhận xét rằng trong ba thừa số ở vế trái của (5) không thể có hai số âm. Thật vậy, nếu trong ba số này có hai số âm, giả sử $\sin\left(\dfrac{B+C}{2} - 45^\circ\right)$ và $\sin\left(\dfrac{C+A}{2} - 45^\circ\right)$ đều âm, từ đó vì mỗi góc đó đều nhỏ hơn $45^\circ$ nên dễ dàng suy ra mỗi góc đó đều âm, từ đó:
$$\frac{A + B + 2C}{2} - 90^\circ < 0 \implies C < 0 \quad (\text{mâu thuẫn}).$$

Nhờ nhận xét trên ta thấy (5) xảy ra khi và chỉ khi cả ba góc trong vế trái của (5) đều dương. Dễ dàng thấy điều này tương đương với $\triangle ABC$ nhọn (đpcm).

Nếu cứ tiếp tục suy diễn như vậy có thể chúng ta sẽ đạt được những kết quả sâu sắc hơn nữa.

Những suy diễn trên đây có lợi hay không? Rất có lợi! Để minh họa một cách cụ thể câu trả lời này, xin giới thiệu với bạn đọc một số đề thi đại học mà các kết quả ta đạt được trong quá trình suy diễn trên xuất hiện một cách cốt yếu khi giải các đề thi này.

**Bài toán 7 (Đề thi vào ĐH Sư phạm Vinh – 1999).** *Cho tam giác $ABC$ nhọn. Chứng minh rằng:*
$$\sin A + \sin B + \sin C > \cos A + \cos B + \cos C.$$

BT7 chỉ là hệ quả của mệnh đề thứ nhất trong BT6.

**Bài toán 8 (Đề thi ĐH Ngoại thương – 2001).** *Các góc của tam giác $ABC$ thỏa mãn điều kiện*
$$\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} - \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} = \frac{1}{2}.$$
*Chứng minh rằng tam giác $ABC$ vuông.*

BT8 được suy ra từ mệnh đề thứ hai trong BT6 với chú ý rằng:
$$\sin A + \sin B + \sin C = 4\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}, \qquad \cos A + \cos B + \cos C = 1 + 4\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

**Bài toán 9 (Đề thi ĐH Sư phạm Hà Nội 2 – 1999).** *Cho tam giác $ABC$ không tù. Chứng minh rằng:*
$$(\sin A)^{2\sin B} + (\sin B)^{2\sin C} + (\sin C)^{2\sin A} > 2.$$

**Lời giải.** Nếu $\triangle ABC$ nhọn thì $0 < \sin^2 A < 1$, $0 < \sin^2 B < 1$ suy ra $(\sin^2 A)^{\sin B} > \sin^2 A$ hay $(\sin A)^{2\sin B} > \sin^2 A$. Tương tự có $(\sin B)^{2\sin C} > \sin^2 B$, $(\sin C)^{2\sin A} > \sin^2 C$.

Từ đó $(\sin A)^{2\sin B} + (\sin B)^{2\sin C} + (\sin C)^{2\sin A} > \sin^2 A + \sin^2 B + \sin^2 C$.

Từ đó và kết quả các BT1, BT4 có điều phải chứng minh.

- Nếu $\triangle ABC$ vuông tại $A$ thì:
$$(\sin A)^{2\sin B} + (\sin B)^{2\sin C} + (\sin C)^{2\sin A} > 1 + \sin^2 B + \sin^2 C = 1 + \sin^2 B + \cos^2 B = 2.$$

**Bài toán 10 (Đề thi ĐH Ngoại thương – 1997).** *Tam giác $ABC$ có các góc $A, B$ nhọn và thỏa mãn điều kiện:*
$$\sin^2 A + \sin^2 B = \sqrt[20]{\sin C}.$$
*Tính góc $C$.*

**Lời giải.** Ta có $\sin^2 A + \sin^2 B + \sin^2 C = \sin^2 C + \sqrt[20]{\sin C} \le 2$.

Từ đó và BT4 với các góc $A, B$ nhọn nên góc $C$ không nhọn. Ta có $\sqrt[20]{\sin C} \ge \sin^2 C$ (do $0 < \sin C \le 1$). Từ đó và giả thiết suy ra:
$$\sin^2 A + \sin^2 B \ge \sin^2 C \implies a^2 + b^2 \ge c^2 \implies \text{góc } C \text{ không tù}.$$
Vậy chỉ xảy ra góc $C$ vuông.

Để kết thúc, xin nhắc lại rằng: mọi bài toán đều có cội nguồn của nó và nhiều khi cái cội nguồn ấy nằm ngay trong sách giáo khoa của các bạn.

## Bài tập áp dụng

Các bạn hãy tìm các bài toán có liên quan với các bài tập sau:

**Bài 1.** Cho tam giác $ABC$ có $\sin^2 A + \sin^2 B + \sin^2 C < 2$. Chứng minh rằng $\tan A \cdot \tan B < 1$.

**Bài 2.** Tính các góc của tam giác $ABC$ biết rằng:
$$\begin{cases} \cos A + \cos B + \cos C = \sqrt{2} \\ \cos^2 A + \cos^2 B + \cos^2 C \ge 1. \end{cases}$$

**Bài 3.** Cho tam giác $ABC$. Chứng minh rằng:
$$1 + \cos A \cos B \cos C \ge 9\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}.$$

*Cuối cùng, xin cảm ơn TS Nguyễn Minh Hà đã động viên và giúp đỡ tôi nhiều trong việc hoàn chỉnh bài viết này.*
