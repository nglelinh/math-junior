---
layout: thtt_article
title: "Tìm hiểu thêm về bất đẳng thức lượng giác trong tam giác"
slug: "08-tim-hieu-them-bat-dang-thuc-luong-giac-trong-tam-giac"
section: "Dành cho các bạn chuẩn bị vào Đại học"
author: "Lê Thống Nhất (Hà Nội)"
issue: 229
month: "07"
year: 1996
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/229/08-tim-hieu-them-bat-dang-thuc-luong-giac-trong-tam-giac/
---

Chuyên đề bất đẳng thức lượng giác trong tam giác thường xuất hiện trong các đề thi tuyển sinh đại học (như Đại học Ngoại thương và Đại học Quốc gia năm 1995). Bài viết này hệ thống một lớp các bất đẳng thức quan trọng xuất phát từ tính lồi, lõm của các hàm số lượng giác cơ bản.

### Bài toán xuất phát 1 *(Đề 120.II)*
Nếu $x, y, z \in [0; \pi]$ thì:
$$\text{(1a)} \quad \frac{\sin x + \sin y}{2} \le \sin\frac{x + y}{2}, \qquad \text{(1b)} \quad \frac{\sin x + \sin y + \sin z}{3} \le \sin\frac{x + y + z}{3}.$$

Áp dụng **(1a)** cho các góc $A, B, C$ của tam giác $ABC$:
$$\frac{\sin A + \sin B}{2} \le \sin\frac{A + B}{2} = \cos\frac{C}{2},$$
đẳng thức xảy ra khi và chỉ khi $\cos\dfrac{A - B}{2} = 1 \iff A = B$.

Viết thêm hai bất đẳng thức tương tự rồi cộng vế theo vế ta thu được:
$$\sin A + \sin B + \sin C \le \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}. \tag{1}$$
Đẳng thức xảy ra khi và chỉ khi $A = B = C$.

Kết hợp với bất đẳng thức Bunhiacôpxki:
$$\sqrt{\sin A} + \sqrt{\sin B} \le \sqrt{2(\sin A + \sin B)} \le \sqrt{4\cos\frac{C}{2}} = 2\sqrt{\cos\frac{C}{2}}.$$
Cộng ba bất đẳng thức tương tự theo vế ta có (chính là đề thi Đại học Ngoại thương năm 1995):
$$\sqrt{\sin A} + \sqrt{\sin B} + \sqrt{\sin C} \le \sqrt{\cos\frac{A}{2}} + \sqrt{\cos\frac{B}{2}} + \sqrt{\cos\frac{C}{2}}. \tag{2}$$

Tương tự phép chứng minh **(1a)**:
$$\sin 2A + \sin 2B = 2\sin(A + B)\cos(A - B) \le 2\sin(A + B) = 2\sin C,$$
suy ra:
$$\sin 2A + \sin 2B + \sin 2C \le \sin A + \sin B + \sin C. \tag{3}$$
Từ $(3)$ dễ dàng suy ra hai bài toán thi đại học năm 1994:
- Tam giác $ABC$ đều $\iff \sin A\cos A + \sin B\cos B + \sin C\cos C = \dfrac{a + b + c}{4R}$ *(ĐH Tổng hợp Hà Nội, khối D, 1994)*.
- Tam giác $ABC$ đều $\iff 2(a\cos A + b\cos B + c\cos C) = a + b + c$ *(ĐH Ngoại ngữ Hà Nội, 1994)*.

Từ **(1b)**, trong mọi tam giác ta suy ra ngay:
$$\sin A + \sin B + \sin C \le \frac{3\sqrt{3}}{2}, \tag{4}$$
$$\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \le \frac{3}{2}. \tag{5}$$

Kết hợp với bất đẳng thức Cô-si:
$$\sin A\sin B\sin C \le \frac{3\sqrt{3}}{8}, \tag{6}$$
$$\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \le \frac{1}{8}. \tag{7}$$

### Bài toán xuất phát 2
Nếu $x, y, z \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ thì:
$$\text{(2a)} \quad \frac{\cos x + \cos y}{2} \le \cos\frac{x + y}{2}, \qquad \text{(2b)} \quad \frac{\cos x + \cos y + \cos z}{3} \le \cos\frac{x + y + z}{3}.$$

Tương tự con đường trên (lưu ý điều kiện miền xác định của $x, y, z$), trong mọi tam giác $ABC$ ta có:
$$\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \le \frac{3\sqrt{3}}{2}, \tag{8}$$
$$\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2} \le \frac{3\sqrt{3}}{8}. \tag{9}$$

Trong mọi tam giác nhọn $ABC$:
$$\cos A + \cos B + \cos C \le \sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}, \tag{10}$$
$$\sqrt{\cos A} + \sqrt{\cos B} + \sqrt{\cos C} \le \sqrt{\sin\frac{A}{2}} + \sqrt{\sin\frac{B}{2}} + \sqrt{\sin\frac{C}{2}}. \tag{11}$$
*(Lưu ý rằng bất đẳng thức $(10)$ vẫn đúng với mọi tam giác.)*

### Bài toán xuất phát 3
Nếu $x, y, z \in \left[0; \dfrac{\pi}{2}\right)$ thì:
$$\text{(3a)} \quad \frac{\tan x + \tan y}{2} \ge \tan\frac{x + y}{2}, \qquad \text{(3b)} \quad \frac{\tan x + \tan y + \tan z}{3} \ge \tan\frac{x + y + z}{3}.$$

**Chứng minh (3a):**
$$\frac{\tan x + \tan y}{2} = \frac{\sin(x + y)}{2\cos x\cos y} = \frac{\sin(x + y)}{\cos(x + y) + \cos(x - y)} \ge \frac{\sin(x + y)}{1 + \cos(x + y)} = \tan\frac{x + y}{2}.$$

Chuyển từ **(3a)** sang **(3b)** tương tự như Bài toán 1, ta thu được trong mọi tam giác nhọn $ABC$:
$$\tan A + \tan B + \tan C \ge 3\sqrt{3}, \tag{12}$$
$$\tan A + \tan B + \tan C \ge \cot\frac{A}{2} + \cot\frac{B}{2} + \cot\frac{C}{2}, \tag{13}$$
$$\sqrt{\tan A} + \sqrt{\tan B} + \sqrt{\tan C} \ge \sqrt{\cot\frac{A}{2}} + \sqrt{\cot\frac{B}{2}} + \sqrt{\cot\frac{C}{2}}. \tag{14}$$
*(Gợi ý chứng minh $(14)$: chứng minh $\tan A\tan B \ge \cot^2\dfrac{C}{2} \Rightarrow \tan A + \tan B \ge 2\sqrt{\tan A\tan B} \ge 2\cot\dfrac{C}{2}$, suy ra $(\sqrt{\tan A} + \sqrt{\tan B})^2 \ge 4\cot\dfrac{C}{2} \Rightarrow \sqrt{\tan A} + \sqrt{\tan B} \ge 2\sqrt{\cot\dfrac{C}{2}}$.)*

Từ **(3b)**, trong mọi tam giác $ABC$ ta cũng có:
$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} \ge \sqrt{3}. \tag{15}$$

### Một số mở rộng và bài toán thi tuyển sinh

Trong mọi tam giác, vì $\cos A + \cos B > 0$ nên $\sin C(\cos A + \cos B) \le \cos A + \cos B$. Cộng ba bất đẳng thức tương tự (dấu bằng không thể đồng thời xảy ra) suy ra:
$$\sin A + \sin B + \sin C < 2(\cos A + \cos B + \cos C) \iff \frac{\sin A + \sin B + \sin C}{\cos A + \cos B + \cos C} < 2 \quad \text{(Đề 116.II)}. \tag{16}$$

Hoàn toàn tương tự, từ $\cos\dfrac{C}{2}\left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2}\right) \le \sin\dfrac{A}{2} + \sin\dfrac{B}{2}$ ta thu được:
$$\frac{\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}}{\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}} < 2 \quad \text{(ĐH Tổng hợp Hà Nội 1993)}. \tag{17}$$

**Đề Đại học Quốc gia năm 1995:** Chứng minh trong mọi tam giác $ABC$:
$$\cos\frac{A - B}{2} + \cos\frac{B - C}{2} + \cos\frac{C - A}{2} \le \cos\frac{1}{3}\left(A - \frac{\pi}{3}\right) + \cos\frac{1}{3}\left(B - \frac{\pi}{3}\right) + \cos\frac{1}{3}\left(C - \frac{\pi}{3}\right). \tag{18}$$

**Lời giải ngắn gọn:** Lưu ý rằng $-\dfrac{\pi}{4} < \dfrac{A - C}{4} < \dfrac{\pi}{4}$ nên $0 < \cos\dfrac{A - C}{4} \le 1$, đồng thời:
$$0 \le \frac{1}{3}\left|B - \frac{\pi}{3}\right| \le \frac{3}{4}\left|B - \frac{\pi}{3}\right| < \frac{\pi}{2} \implies \cos\frac{1}{3}\left|B - \frac{\pi}{3}\right| \ge \cos\frac{3}{4}\left|B - \frac{\pi}{3}\right| > 0.$$
Do đó:
$$\begin{aligned}
\frac{1}{2}\left(\cos\frac{A - B}{2} + \cos\frac{B - C}{2}\right) &= \cos\frac{A - C}{4}\cos\frac{A + C - 2B}{4} \\
&= \cos\frac{A - C}{4}\cos\frac{3}{4}\left(\frac{\pi}{3} - B\right) \\
&\le \cos\frac{3}{4}\left|B - \frac{\pi}{3}\right| \le \cos\frac{1}{3}\left(B - \frac{\pi}{3}\right).
\end{aligned}$$
Cộng ba bất đẳng thức tương tự theo vế ta được $(18)$; đẳng thức xảy ra khi và chỉ khi $A = B = C$.

Mở rộng theo cách trên, với mọi $k \in \left[0; \dfrac{3}{4}\right]$ ta có:
$$\cos\frac{A - B}{2} + \cos\frac{B - C}{2} + \cos\frac{C - A}{2} \le \cos k\left(A - \frac{\pi}{3}\right) + \cos k\left(B - \frac{\pi}{3}\right) + \cos k\left(C - \frac{\pi}{3}\right). \tag{19}$$

Tương tự, từ $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} = 2\cos\dfrac{A + B}{4}\cos\dfrac{A - B}{4}$ với $\cos\dfrac{A + B}{4} > \dfrac{\sqrt{2}}{2}$ và $0 \le \left|\dfrac{A - B}{4}\right| \le k|A - B| < \dfrac{\pi}{2}$ (với $k \in \left[\dfrac{1}{4}; \dfrac{1}{2}\right]$), suy ra:
$$\sqrt{2}\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) > \cos k(A - B) + \cos k(B - C) + \cos k(C - A). \tag{20}$$
(Dấu bằng trong $(20)$ không xảy ra.)

### Bài tập tự luyện

1. Chứng minh rằng nếu $A, B, C$ là các góc không tù của một tam giác thì:
$$\sin A + \sin B + \sin C > \cos A + \cos B + \cos C. \tag{21}$$
2. Chứng minh rằng nếu tam giác $ABC$ nhọn thì:
$$(\cos A + \cos B + \cos C)^2 \le \sin^2 A + \sin^2 B + \sin^2 C. \tag{22}$$
Hỏi trong mọi tam giác $ABC$, bất đẳng thức sau có đúng không?
$$\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)^2 \le \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \cos^2\frac{C}{2}.$$
