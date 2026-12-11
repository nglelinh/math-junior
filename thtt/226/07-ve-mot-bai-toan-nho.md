---
layout: thtt_article
title: "Về một bài toán nhỏ"
slug: "07-ve-mot-bai-toan-nho"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Đoàn Quang Mạnh (Hải Phòng)"
issue: 226
month: "04"
year: 1996
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/226/07-ve-mot-bai-toan-nho/
---

Trong bộ *"Đề thi tuyển sinh vào các trường Đại học, Cao đẳng và Trung học chuyên nghiệp"* có một bài toán lượng giác khá thú vị:

### Bài toán 1 *(Đề 27.II.2)*
Giả sử $ABC$ là tam giác thỏa mãn điều kiện:
$$2(a\cos A + b\cos B + c\cos C) = a + b + c. \tag{1}$$

Chứng minh rằng tam giác $ABC$ đều.

**Lời giải.** Bên cạnh cách giải thông thường trong đáp án, ta có thể giải theo hướng gọn đẹp sau. Áp dụng định lí hàm số sin cho (1):
$$2(\sin A\cos A + \sin B\cos B + \sin C\cos C) = \sin A + \sin B + \sin C$$
$$\implies \sin 2A + \sin 2B + \sin 2C = \sin A + \sin B + \sin C.$$

Viết vế trái dưới dạng tổng các cặp:
$$\frac{1}{2}(\sin 2A + \sin 2B) + \frac{1}{2}(\sin 2B + \sin 2C) + \frac{1}{2}(\sin 2C + \sin 2A) = \sin A + \sin B + \sin C$$
$$\implies \sin(B + C)\cos(B - C) + \sin(C + A)\cos(C - A) + \sin(A + B)\cos(A - B) = \sin A + \sin B + \sin C$$
$$\implies \sin A\cos(B - C) + \sin B\cos(C - A) + \sin C\cos(A - B) = \sin A + \sin B + \sin C$$
$$\implies \sin A\left[1 - \cos(B - C)\right] + \sin B\left[1 - \cos(C - A)\right] + \sin C\left[1 - \cos(A - B)\right] = 0.$$

Vì trong mọi tam giác $ABC$ ta luôn có $\sin A, \sin B, \sin C > 0$ và $1 - \cos(B - C) \ge 0$, $1 - \cos(C - A) \ge 0$, $1 - \cos(A - B) \ge 0$, nên dấu bằng phải xảy ra đồng thời ở cả ba số hạng, tức là $A = B = C$. Vậy $\triangle ABC$ đều.

Thực chất, Bài toán 1 có thể phát biểu gọn và bản chất hơn như sau:

### Bài toán 1'
Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi:
$$\sin A + \sin B + \sin C = \sin 2A + \sin 2B + \sin 2C.$$

Từ Bài toán 1', ta tự nhiên nghĩ tới các dạng tương tự đối với $\cos$, $\tan$ và $\cot$:

---

### Bài toán 2
Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi:
$$\cos A + \cos B + \cos C + \cos 2A + \cos 2B + \cos 2C = 0. \tag{2}$$

**Lời giải.** Chỉ cần chứng minh điều kiện đủ. Biến đổi (2) tương tự Bài toán 1 bằng cách ghép cặp $\dfrac{1}{2}(\cos 2B + \cos 2C) = -\cos A\cos(B - C)$, ta thu được:
$$\cos A\left[1 - \cos(B - C)\right] + \cos B\left[1 - \cos(C - A)\right] + \cos C\left[1 - \cos(A - B)\right] = 0. \tag{*}$$

Mặt khác, trong mọi tam giác $ABC$ ta luôn có hai đồng nhất thức quen thuộc:
$$\begin{cases} \cos A + \cos B + \cos C = 1 + 4\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \\ \cos 2A + \cos 2B + \cos 2C = -1 - 4\cos A\cos B\cos C. \end{cases}$$

Cộng hai đẳng thức này và kết hợp với (2) suy ra:
$$\cos A\cos B\cos C = \sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} > 0,$$
chứng tỏ $\triangle ABC$ nhọn, tức $\cos A, \cos B, \cos C > 0$. Do đó cả ba số hạng ở vế trái $(*)$ đều không âm, suy ra $\cos(B - C) = \cos(C - A) = \cos(A - B) = 1$, hay $\triangle ABC$ đều.

*(Nhận xét: cách giải thông thường trong bộ đề cho Bài toán 1 không mở rộng được sang Bài toán 2.)*

---

### Bài toán 3
Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi:
$$\tan A + \tan B + \tan C + \tan 2A + \tan 2B + \tan 2C = 0. \tag{3}$$

**Lời giải.** Ta chứng minh điều kiện đủ. Không mất tính tổng quát giả sử $C \le B \le A$. Xét $5$ trường hợp:

1. **$C \le B < \dfrac{\pi}{4} < \dfrac{3\pi}{4} \le A$:** Khi đó $\tan A\tan B\tan C < 0$ và $\tan 2A\tan 2B\tan 2C < 0$. Sử dụng đồng nhất thức $\sum \tan X = \prod \tan X$ cho hai bộ góc $(A, B, C)$ và $(2A, 2B, 2C)$ suy ra tổng ở vế trái (3) nhỏ hơn $0$, mâu thuẫn.

2. **$C < \dfrac{\pi}{4} < B < \dfrac{\pi}{2} < A < \dfrac{3\pi}{4}$:** Tương tự, $\tan A\tan B\tan C < 0$ và $\tan 2A\tan 2B\tan 2C < 0$, dẫn đến mâu thuẫn.

3. **$C \le B < \dfrac{\pi}{4} < \dfrac{\pi}{2} < A < \dfrac{3\pi}{4}$:** Khi đó $0 < 2A - \pi,\; 2B,\; 2C < \dfrac{\pi}{2}$. Áp dụng tính lồi của hàm $y = \tan x$ trên $\left(0, \dfrac{\pi}{2}\right)$:
$$\tan 2A + \tan 2B + \tan 2C = \tan(2A - \pi) + \tan 2B + \tan 2C$$
$$\ge \tan\frac{2A - \pi + 2B}{2} + \tan\frac{2B + 2C}{2} + \tan\frac{2C + 2A - \pi}{2}$$
$$= \tan\!\left(\frac{\pi}{2} - C\right) + \tan(B + C) + \tan\!\left(\frac{\pi}{2} - B\right) > -\tan C - \tan A - \tan B.$$
Suy ra $\tan A + \tan B + \tan C + \tan 2A + \tan 2B + \tan 2C > 0$, mâu thuẫn với (3).

4. **$C < \dfrac{\pi}{4} < B \le A < \dfrac{\pi}{2}$:** Khi đó $\tan A\tan B\tan C > 0$ và $\tan 2A\tan 2B\tan 2C > 0$, nên tổng lớn hơn $0$, loại.

5. **$\dfrac{\pi}{4} < C \le B \le A < \dfrac{\pi}{2}$:** Khi đó $0 < \pi - 2A,\; \pi - 2B,\; \pi - 2C < \dfrac{\pi}{2}$. Áp dụng tính lồi của hàm $\tan x$ trên $\left(0, \dfrac{\pi}{2}\right)$:
$$-\tan 2A - \tan 2B - \tan 2C = \tan(\pi - 2A) + \tan(\pi - 2B) + \tan(\pi - 2C)$$
$$\ge \tan\frac{(\pi - 2A) + (\pi - 2B)}{2} + \tan\frac{(\pi - 2B) + (\pi - 2C)}{2} + \tan\frac{(\pi - 2C) + (\pi - 2A)}{2}$$
$$= \tan C + \tan A + \tan B.$$
Do đó $\tan A + \tan B + \tan C + \tan 2A + \tan 2B + \tan 2C \le 0$ $(***)$. Kết hợp với (3), dấu đẳng thức phải xảy ra ở $(***)$, dẫn đến $\pi - 2A = \pi - 2B = \pi - 2C \implies A = B = C$. Vậy $\triangle ABC$ đều.

---

### Bài toán 4
Chứng minh rằng tam giác $ABC$ đều khi và chỉ khi:
$$\cot A + \cot B + \cot C + \cot 2A + \cot 2B + \cot 2C = 0. \tag{4}$$

**Lời giải.** Với điều kiện đủ, thay $\cot X = \dfrac{1}{\tan X}$ và $\cot 2X = \dfrac{1 - \tan^2 X}{2\tan X}$ vào (4):
$$\frac{1}{\tan A} + \frac{1}{\tan B} + \frac{1}{\tan C} + \frac{1 - \tan^2 A}{2\tan A} + \frac{1 - \tan^2 B}{2\tan B} + \frac{1 - \tan^2 C}{2\tan C} = 0$$
$$\implies 3\left(\frac{1}{\tan A} + \frac{1}{\tan B} + \frac{1}{\tan C}\right) = \tan A + \tan B + \tan C$$
$$\implies \frac{3(\tan A\tan B + \tan B\tan C + \tan C\tan A)}{\tan A\tan B\tan C} = \tan A + \tan B + \tan C.$$

Vì trong mọi tam giác không vuông ta có $\tan A\tan B\tan C = \tan A + \tan B + \tan C$, đẳng thức trên cho:
$$3(\tan A\tan B + \tan B\tan C + \tan C\tan A) = (\tan A + \tan B + \tan C)^2$$
$$\iff (\tan A - \tan B)^2 + (\tan B - \tan C)^2 + (\tan C - \tan A)^2 = 0 \implies A = B = C.$$

Vậy $\triangle ABC$ đều.

---

### Bài toán 5 *(Tổng hợp)*
Cho tam giác $ABC$. Chứng minh rằng năm điều kiện sau là tương đương:
a) $\triangle ABC$ đều;
b) $\sin A + \sin B + \sin C = \sin 2A + \sin 2B + \sin 2C$;
c) $\cos A + \cos B + \cos C + \cos 2A + \cos 2B + \cos 2C = 0$;
d) $\tan A + \tan B + \tan C + \tan 2A + \tan 2B + \tan 2C = 0$;
e) $\cot A + \cot B + \cot C + \cot 2A + \cot 2B + \cot 2C = 0$.

*Lời nhắn gửi:* Hành trình từ Bài toán 1 đến Bài toán 5 cho thấy giá trị của việc học tập chủ động và sáng tạo — không ỷ lại vào đáp án có sẵn mà luôn tìm tòi lời giải riêng và khai thác các mở rộng tự nhiên từ một bài toán nhỏ.
