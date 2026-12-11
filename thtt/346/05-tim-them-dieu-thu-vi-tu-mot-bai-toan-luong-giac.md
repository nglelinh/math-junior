---
layout: thtt_article
title: "Tìm thêm điều thú vị từ một bài toán lượng giác"
issue: 346
order: 5
section: "Chuẩn bị thi vào Đại học"
author: "Trịnh Tuân (GV Đại học Thủy Lợi Hà Nội)"
magazine_pages: "9–10"
lang: vi
permalink: /thtt/346/05-tim-them-dieu-thu-vi-tu-mot-bai-toan-luong-giac/
---

Trong các kì thi đại học hàng năm, khi đứng trước các bài toán tam giác lượng không ít các bạn đã lúng túng! Trong bài viết này từ một bài toán quen thuộc chúng tôi muốn tìm hiểu thêm các bài toán "vệ tinh" của nó. Việc làm này phần nào gây được nhiều hứng thú trong học tập của các bạn, góp phần giúp các bạn đỡ lúng túng hơn trong các kì thi.

Hẳn các bạn đã từng biết bài toán (BT) quen thuộc sau đây.

### Bài toán 1

Cho tam giác $ABC$. Đặt $T = \sin^2 A + \sin^2 B + \sin^2 C$, chứng minh rằng:

- **1.a)** $T < 2$ khi tam giác $ABC$ tù; $T = 2$ khi tam giác $ABC$ vuông; $T > 2$ khi tam giác $ABC$ nhọn.
- **1.b)** $T \le \dfrac{9}{4}$.

Việc chứng minh (1.a), (1.b) xin dành cho bạn đọc. Bây giờ chúng ta đi tìm mối quan hệ của nó với một số bài toán khác.

### Bài toán 2

Các góc của tam giác $ABC$ thỏa mãn

$$\sin^2 A + \sin^2 B + \sin^2 C < 2.$$

Chứng minh $\operatorname{tg} A \cdot \operatorname{tg} B < 1$. *(Đề thi ĐHQG Hà Nội – 1996)*

**Lời giải.** Từ giả thiết và nhờ BT (1.a) ta thấy tam giác $ABC$ tù. Nếu góc $A$ hoặc $B$ tù thì điều chứng minh là hiển nhiên, nếu góc $C$ tù thì khi đó

$$\widehat{A} + \widehat{B} < \frac{\pi}{2} \Leftrightarrow \widehat{B} < \frac{\pi}{2} - \widehat{A} \Rightarrow 0 \le \operatorname{tg} B < \operatorname{tg}\!\left(\frac{\pi}{2} - A\right) = \operatorname{cotg} A.$$

Vậy $\operatorname{tg} A \cdot \operatorname{tg} B < \operatorname{tg} A \cdot \operatorname{cotg} A = 1$.

### Bài toán 3

Các góc của tam giác $ABC$ thỏa mãn $\cos 2A + \cos 2B + \cos 2C \ge -1$. Chứng minh rằng $\sin A + \sin B + \sin C \le 1 + \sqrt{2}$. *(Đề thi ĐHQG Hà Nội – 1999)*

**Lời giải.** Từ giả thiết:

$$-1 \le \cos 2A + \cos 2B + \cos 2C = 3 - 2(\sin^2 A + \sin^2 B + \sin^2 C) \Rightarrow \sin^2 A + \sin^2 B + \sin^2 C \le 2.$$

Sử dụng BT (1.a) ta thấy tam giác $ABC$ không nhọn. Giả sử góc $A$ lớn nhất, khi đó $\widehat{A} \ge \dfrac{\pi}{2}$, lúc đó $b^2 + c^2 \le a^2$, hay $\sin^2 B + \sin^2 C \le \sin^2 A$ (1).

Mặt khác

$$\sin^2 B + \sin^2 C \ge \frac{1}{2}(\sin B + \sin C)^2. \tag{2}$$

Từ (1), (2) ta có

$$\sin B + \sin C \le \sqrt{2}\sin A \Leftrightarrow \sin A + \sin B + \sin C \le (1 + \sqrt{2})\sin A \le 1 + \sqrt{2}.$$

Đẳng thức xảy ra khi tam giác $ABC$ là tam giác vuông cân tại $A$.

*Nhận xét.* Lời giải này còn giúp các bạn nhận được lời giải cho bài toán sau đây.

### Bài toán 4

Tam giác $ABC$ có cạnh $a, b, c$ thỏa mãn $b^2 + c^2 \le a^2$ và $\sin A + \sin B + \sin C = 1 + \sqrt{2}$. Tính các góc $A, B, C$. *(Đề thi ĐH Ngoại thương TP. HCM, khối A, 1998)*

**Kết quả:** $\widehat{A} = 90^\circ$, $\widehat{B} = \widehat{C} = 45^\circ$.

### Bài toán 5

Cho tam giác $ABC$ nhọn. Chứng minh rằng:

$$(\sin A)^{2\sin B} + (\sin B)^{2\sin C} + (\sin C)^{2\sin A} > 2.$$

Bất đẳng thức trên còn đúng nữa không khi tam giác $ABC$ là tam giác vuông? *(Đề thi ĐHSP Hà Nội II, khối A – 1999)*

**Lời giải.** Có lẽ các bạn cảm thấy khó khăn khi gặp phải dạng toán này? Song thực chất chỉ cần so sánh các số mũ này với $2$. Tức là $2\sin B < 2$, $2\sin C < 2$, $2\sin A < 2$ vì ở đây tam giác $ABC$ nhọn.

Như vậy $(\sin A)^{2\sin B} > \sin^2 A$; $(\sin B)^{2\sin C} > \sin^2 B$ và $(\sin C)^{2\sin A} > \sin^2 C$. Cộng các BĐT này theo vế và sử dụng BT (1.a) chúng ta nhận được điều phải chứng minh.

Bây giờ giả sử tam giác $ABC$ vuông tại $C$. Khi đó

$$(\sin A)^{2\sin B} + (\sin B)^{2\sin C} + (\sin C)^{2\sin A} = (\sin A)^{2\sin B} + \sin^2 B + 1 > \sin^2 A + \sin^2 B + 1 = \sin^2 A + \cos^2 A + 1 = 2.$$

Nghĩa là BĐT trên vẫn đúng khi tam giác $ABC$ vuông.

### Bài toán 6

Tam giác $ABC$ có hai góc nhọn $A, B$ và thỏa mãn $\sin^2 A + \sin^2 B = \sqrt{\sin C}$. Tính số đo góc $C$.

**Lời giải.** Vì $\sin C \in (0; 1]$ nên

$$\sin^2 A + \sin^2 B = \sqrt{\sin C} \ge \sin^2 C \Leftrightarrow a^2 + b^2 \ge c^2.$$

Suy ra $\widehat{C} \le \dfrac{\pi}{2}$. Mặt khác, giả thiết cho các góc $A, B$ nhọn. Vì vậy tam giác $ABC$ là tam giác không có góc tù.

Từ giả thiết $\sin^2 A + \sin^2 B = \sqrt{\sin C}$ suy ra

$$\sin^2 A + \sin^2 B + \sin^2 C = \sqrt{\sin C} + \sin^2 C.$$

Chúng ta lại tiếp tục sử dụng BT (1.a) nhận được $\sqrt{\sin C} + \sin^2 C \ge 2$. Vậy $\widehat{C} = 90^\circ$.

*Nhận xét.* Các bạn để ý rằng bậc của căn thức trong bài toán 6 có thể thay đổi mà không ảnh hưởng đến kết quả.

### Bài toán 7

Cho tam giác $ABC$ với độ dài các trung tuyến là $m_a, m_b, m_c$ và $R$ là bán kính đường tròn ngoại tiếp. Đặt $T = m_a^2 + m_b^2 + m_c^2$. Chứng minh rằng:

- $T > 6R^2$ khi tam giác $ABC$ nhọn;
- $T = 6R^2$ khi tam giác $ABC$ vuông;
- $T < 6R^2$ khi tam giác $ABC$ tù.

**Lời giải.** Áp dụng công thức đường trung tuyến và định lí sin trong tam giác, ta có

$$T = m_a^2 + m_b^2 + m_c^2 = \frac{3}{4}(a^2 + b^2 + c^2) = 3R^2(\sin^2 A + \sin^2 B + \sin^2 C).$$

Nhờ BT (1.a) ta suy ra điều phải chứng minh.

### Bài toán 8

Cho tam giác $ABC$. Chứng minh rằng $m_a + m_b + m_c \le \dfrac{9R}{2}$.

**Lời giải.** Sử dụng BĐT Bunhiacovski, công thức đường trung tuyến, định lí sin trong tam giác và BT (1.b) ta có

$$(m_a + m_b + m_c)^2 \le 3(m_a^2 + m_b^2 + m_c^2) = \frac{9}{4}(a^2 + b^2 + c^2) = 9R^2(\sin^2 A + \sin^2 B + \sin^2 C) \le \frac{81R^2}{4}$$

$$\Rightarrow m_a + m_b + m_c \le \frac{9R}{2}.$$

Đẳng thức xảy ra khi tam giác $ABC$ đều.

Các bạn để ý rằng khi đánh giá vế trái của BT 8 qua BĐT Cauchy ta nhận được:

### Bài toán 9

Chứng minh rằng với mọi tam giác $ABC$ ta có

$$m_a m_b m_c \le \frac{27R^3}{8}.$$

*(Đề thi ĐH Ngoại Thương, khối A – 1996)*

### Bài toán 10

Cho tam giác $ABC$. Đặt

$$M = \frac{\sin^2 A + \sin^2 B + \sin^2 C}{\cos^2 A + \cos^2 B + \cos^2 C}.$$

Tìm giá trị lớn nhất của $M$. *(Đề thi ĐH Thủy Lợi Hà Nội – 1998)*

**Lời giải.**

$$M = \frac{3}{\cos^2 A + \cos^2 B + \cos^2 C} - 1 = \frac{3}{3 - (\sin^2 A + \sin^2 B + \sin^2 C)} - 1.$$

Chúng ta thấy rằng $M$ đạt giá trị lớn nhất khi và chỉ khi $T = \sin^2 A + \sin^2 B + \sin^2 C$ đạt giá trị lớn nhất.

Nhờ BT (1.b) có $M \le 3$. Vậy $\max(M) = 3$ đạt được khi tam giác $ABC$ đều.

---

Xin gửi đến các bạn một số bài toán kiểu như (1.a), (1.b) để các bạn tìm hiểu.

Chứng minh rằng với mọi tam giác $ABC$, ta có:

1. $\operatorname{cotg} A = \dfrac{b^2 + c^2 - a^2}{4S_{ABC}}$.
2. $a = r\left(\operatorname{cotg}\dfrac{B}{2} + \operatorname{cotg}\dfrac{C}{2}\right)$.
3. $\operatorname{tg}\dfrac{A}{2} = \sqrt{\dfrac{(p - b)(p - c)}{p(p - a)}}$.
4. $S_{ABC} \le \dfrac{\sqrt{3}}{9}p^2$ ($p$ là nửa chu vi $\triangle ABC$).
