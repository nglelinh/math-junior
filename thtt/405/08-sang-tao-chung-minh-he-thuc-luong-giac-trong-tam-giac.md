---
layout: thtt_article
title: "Sáng tạo và chứng minh các hệ thức lượng giác trong tam giác nhờ phép biến đổi tuyến tính góc"
slug: "08-sang-tao-chung-minh-he-thuc-luong-giac-trong-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Lê Thị Thu Huyền (GV THPT Lê Viết Tạo, Hoằng Hóa, Thanh Hóa), Phùng Thị Oanh (GV Trường PT Vùng cao Việt Bắc, Thái Nguyên), Tạ Duy Phượng (Viện Toán học Việt Nam)"
issue: 405
month: "03"
year: 2011
magazine_pages: "12–14"
pages: "12–14"
lang: vi
permalink: /thtt/405/08-sang-tao-chung-minh-he-thuc-luong-giac-trong-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/405/photos/header-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Bài viết phân loại các hệ thức lượng giác trong tam giác theo tiêu chí *biến đổi tuyến tính góc*. Nhờ phép biến đổi này, ta nhận ra nhiều hệ thức thực chất là *các cặp bài trùng* (suy ra từ nhau trực tiếp), đồng thời có thể sáng tạo và chứng minh nhiều hệ thức lượng giác mới từ các hệ thức đã biết.

### Ý tưởng và dạng tổng quát

**Ý tưởng:** Dùng phép biến đổi tuyến tính góc để tạo tam giác mới $A_1B_1C_1$ từ tam giác $ABC$, rồi áp dụng một hệ thức đã biết cho $A_1B_1C_1$ để thu được hệ thức mới cho $ABC$.

**Dạng tổng quát:**

$$\begin{cases} A_1 = k_{11}A + k_{12}B + k_{13}C + \lambda_1\pi, \\ B_1 = k_{21}A + k_{22}B + k_{23}C + \lambda_2\pi, \\ C_1 = k_{31}A + k_{32}B + k_{33}C + \lambda_3\pi, \\ A_1 + B_1 + C_1 = \pi, \; A_1 > 0, \; B_1 > 0, \; C_1 > 0. \end{cases} \qquad (*)$$

Hệ $(*)$ gồm 4 phương trình và 3 bất đẳng thức chứa 12 hệ số $k_{ij}, \lambda_i$ ($i, j = 1, 2, 3$). Các phép biến đổi tuyến tính góc được khai thác trong bài:

1. $A_1 = \dfrac{\pi - A}{2}; \; B_1 = \dfrac{\pi - B}{2}; \; C_1 = \dfrac{\pi - C}{2};$
2. $A_2 = \dfrac{A + 2B}{3}; \; B_2 = \dfrac{B + 2C}{3}; \; C_2 = \dfrac{C + 2A}{3};$
3. $A_3 = \dfrac{\pi + A}{4}; \; B_3 = \dfrac{\pi + B}{4}; \; C_3 = \dfrac{\pi + C}{4};$
4. $A_4 = \pi - 2A; \; B_4 = \pi - 2B; \; C_4 = \pi - 2C$ (khi $ABC$ là tam giác nhọn); ...

### Mệnh đề 1 và các hệ quả

**Mệnh đề 1.** *Cho tam giác $ABC$. Với $n \ge 2$ thì*

$$A_1 = \frac{B + (n - 1)C}{n}; \quad B_1 = \frac{C + (n - 1)A}{n}; \quad C_1 = \frac{A + (n - 1)B}{n}$$

*cũng là ba góc (đều nhỏ hơn $\dfrac{(n - 1)\pi}{n}$) của một tam giác.*

**Chứng minh.** Vì $A, B, C$ là ba góc tam giác nên $0 < A, B, C < \pi$ và $A + B + C = \pi$. Do đó

$$0 < A_1 = \frac{B + (n - 1)C}{n} \le \frac{(n - 1)(B + C)}{n} < \frac{(n - 1)\pi}{n}.$$

Tương tự $0 < B_1, C_1 < \dfrac{(n - 1)\pi}{n}$, và $A_1 + B_1 + C_1 = \pi$. Suy ra đpcm. $\square$

Cho $n = 2$, từ Mệnh đề 1 ta có:

**Hệ quả 1.1.** *Nếu $A, B, C$ là ba góc tam giác thì $A_2 = \dfrac{B + C}{2}, B_2 = \dfrac{C + A}{2}, C_2 = \dfrac{A + B}{2}$ cũng là ba góc của một tam giác.*

**Nhận xét 1.1.** Vì $\dfrac{B + C}{2} = \dfrac{\pi - A}{2}$ nên phép biến đổi trên chính là $A_3 = \dfrac{\pi - A}{2}, B_3 = \dfrac{\pi - B}{2}, C_3 = \dfrac{\pi - C}{2}$.

**Nhận xét 1.2.** Vì $\cos A_3 = \cos\dfrac{\pi - A}{2} = \sin\dfrac{A}{2}$ (và tương tự cho $\sin A_3, \tan A_3, \cot A_3$), nên từ mỗi hệ thức chứa $\cos A_3, \cos B_3, \cos C_3$ ta suy ngay ra hệ thức chứa $\sin\dfrac{A}{2}, \sin\dfrac{B}{2}, \sin\dfrac{C}{2}$ mà không cần biến đổi lượng giác.

**Bài 1.1.** *Chứng minh với mọi tam giác $ABC$ ta có*

$$\cos^2 A + \cos^2 B + \cos^2 C = 1 - 2\cos A \cos B \cos C. \qquad (1.1)$$

**Chứng minh.**

$$\cos^2 A + \cos^2 B + \cos^2 C = \frac{1 + \cos 2A}{2} + \frac{1 + \cos 2B}{2} + \cos^2 C$$

$$= 1 + \cos(A + B)\cos(A - B) - \cos C\cos(A + B) = 1 - \cos C\big(\cos(A - B) + \cos(A + B)\big) = 1 - 2\cos C\cos A\cos B. \quad \square$$

**Bài 1.2.** *Chứng minh với mọi tam giác $ABC$ ta có*

$$\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2} = 1 - 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \qquad (1.2)$$

**Chứng minh.** Áp dụng $(1.1)$ cho tam giác $A_3B_3C_3$ với $A_3 = \dfrac{\pi - A}{2}, B_3 = \dfrac{\pi - B}{2}, C_3 = \dfrac{\pi - C}{2}$:

$$\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2} = \cos^2 A_3 + \cos^2 B_3 + \cos^2 C_3 = 1 - 2\cos A_3 \cos B_3 \cos C_3 = 1 - 2\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2}. \quad \square$$

### Các cặp bài trùng tiêu biểu

Tương tự như cặp (1.1)–(1.2), chỉ cần chứng minh bài (.1) là suy ra bài (.2):

- **Bài 2.1.** $\cot A\cot B + \cot B\cot C + \cot C\cot A = 1$.
- **Bài 2.2.** $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{A}{2}\tan\dfrac{C}{2} = 1$.
- **Bài 3.1.** $\tan A + \tan B + \tan C = \tan A\tan B\tan C$, và nếu $ABC$ nhọn thì $\tan A + \tan B + \tan C = \tan A\tan B\tan C \ge 3\sqrt{3}$.
- **Bài 3.2.** $\cot\dfrac{A}{2} + \cot\dfrac{B}{2} + \cot\dfrac{C}{2} = \cot\dfrac{A}{2}\cot\dfrac{B}{2}\cot\dfrac{C}{2} \ge 3\sqrt{3}$.
- **Bài 4.1.** $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$.
- **Bài 4.2.** $\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2} \le \dfrac{3\sqrt{3}}{2}$.
- **Bài 5.1.** $\cos A\cos B\cos C \le \dfrac{1}{8}$.
- **Bài 5.2.** $\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \dfrac{1}{8}$.
- **Bài 6.1.** $0 < \sin A\sin B\sin C \le \dfrac{3\sqrt{3}}{8}$.
- **Bài 6.2.** $0 < \cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2} \le \dfrac{3\sqrt{3}}{8}$.
- **Bài 7.1.** $1 < \cos A + \cos B + \cos C \le \dfrac{3}{2}$.
- **Bài 7.2.** $1 < \sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} \le \dfrac{3}{2}$.
- **Bài 8.1.** $2 < \sin^2 A + \sin^2 B + \sin^2 C \le \dfrac{9}{4}$.
- **Bài 8.2.** $2 < \cos^2\dfrac{A}{2} + \cos^2\dfrac{B}{2} + \cos^2\dfrac{C}{2} \le \dfrac{9}{4}$.
- **Bài 9.1.** $\dfrac{\sin A + \sin B + \sin C}{\cos A + \cos B + \cos C} < 2$.
- **Bài 9.2.** $\dfrac{\cos\dfrac{A}{2} + \cos\dfrac{B}{2} + \cos\dfrac{C}{2}}{\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}} < 2$.

### Sáng tạo hệ thức mới từ Mệnh đề 1 và Mệnh đề 2

Từ Mệnh đề 1 và Bài 1.1 ta suy ra ngay:

**Bài 1.3.** *Với mọi tam giác $ABC$ và mọi $n \ge 2$ ta có*

$$\cos^2\frac{A + (n - 1)B}{n} + \cos^2\frac{B + (n - 1)C}{n} + \cos^2\frac{C + (n - 1)A}{n} = 1 - 2\cos\frac{A + (n - 1)B}{n}\cos\frac{B + (n - 1)C}{n}\cos\frac{C + (n - 1)A}{n}. \qquad (1.3)$$

Cho $n = 4$, ta có:

**Hệ quả 1.2.** *Nếu $A, B, C$ là ba góc tam giác thì $A_4 = \dfrac{B + 3C}{4}, B_4 = \dfrac{C + 3A}{4}, C_4 = \dfrac{A + 3B}{4}$ cũng là ba góc của một tam giác.*

**Nhận xét 1.2.** Vì $A_4 = \dfrac{B + 3C}{4} = \dfrac{\pi}{2} - \dfrac{B - C + 2A}{4}$ nên $\cos A_4 = \sin\dfrac{B - C + 2A}{4}$. Áp dụng $(1.1)$ cho tam giác $A_4B_4C_4$ ta được:

**Bài 1.4.** *Trong mọi tam giác $ABC$ ta có*

$$\sin^2\frac{A - B + 2C}{4} + \sin^2\frac{B - C + 2A}{4} + \sin^2\frac{C - A + 2B}{4} = 1 - 2\sin\frac{A - B + 2C}{4}\sin\frac{B - C + 2A}{4}\sin\frac{C - A + 2B}{4}. \qquad (1.4)$$

**Mệnh đề 2.** *Nếu $A, B, C$ là ba góc tam giác thì $A_5 = \dfrac{\pi + (n - 3)A}{n}$, $B_5 = \dfrac{\pi + (n - 3)B}{n}$, $C_5 = \dfrac{\pi + (n - 3)C}{n}$ với mọi $n \ge 4$ cũng là ba góc đều nhỏ hơn $\dfrac{(n - 2)\pi}{n}$ của một tam giác.*

Từ Mệnh đề 2 và Bài 1.1 ta có:

**Bài 1.5.** *Với mọi tam giác $ABC$ và mọi $n \ge 4$ ta có*

$$\cos^2\frac{\pi + (n - 3)A}{n} + \cos^2\frac{\pi + (n - 3)B}{n} + \cos^2\frac{\pi + (n - 3)C}{n} = 1 - 2\cos\frac{\pi + (n - 3)A}{n}\cos\frac{\pi + (n - 3)B}{n}\cos\frac{\pi + (n - 3)C}{n}. \qquad (1.5)$$

**Hệ quả 2.1.** *Nếu $A, B, C$ là ba góc tam giác thì $A_6 = \dfrac{\pi + A}{4}, B_6 = \dfrac{\pi + B}{4}, C_6 = \dfrac{\pi + C}{4}$ là ba góc nhọn của một tam giác.*

**Bài 1.6.** *Với mọi tam giác $ABC$ ta có*

$$\cos^2\frac{\pi + A}{4} + \cos^2\frac{\pi + B}{4} + \cos^2\frac{\pi + C}{4} = 1 - 2\cos\frac{\pi + A}{4}\cos\frac{\pi + B}{4}\cos\frac{\pi + C}{4}. \qquad (1.6)$$

**Nhận xét 2.1.** Vì $A_6 = \dfrac{\pi + A}{4} = \dfrac{2\pi - (B + C)}{4} = \dfrac{\pi}{2} - \dfrac{B + C}{4}$, nên phép biến đổi $(A_6, B_6, C_6)$ trùng với $A_7 = \dfrac{\pi}{2} - \dfrac{B + C}{4}, B_7 = \dfrac{\pi}{2} - \dfrac{C + A}{4}, C_7 = \dfrac{\pi}{2} - \dfrac{A + B}{4}$. Do $\cos A_7 = \sin\dfrac{B + C}{4}$, áp dụng $(1.6)$ ta thu được:

**Bài 1.7.** *Với mọi tam giác $ABC$ ta có*

$$\sin^2\frac{A + B}{4} + \sin^2\frac{B + C}{4} + \sin^2\frac{C + A}{4} = 1 - 2\sin\frac{A + B}{4}\sin\frac{B + C}{4}\sin\frac{C + A}{4}. \qquad (1.7)$$

**Chứng minh.** Áp dụng $(1.6)$ ta được

$$\sin^2\frac{A + B}{4} + \sin^2\frac{B + C}{4} + \sin^2\frac{C + A}{4} = \cos^2\frac{\pi + C}{4} + \cos^2\frac{\pi + A}{4} + \cos^2\frac{\pi + B}{4}$$

$$= 1 - 2\cos\frac{\pi + A}{4}\cos\frac{\pi + B}{4}\cos\frac{\pi + C}{4} = 1 - 2\sin\frac{B + C}{4}\sin\frac{C + A}{4}\sin\frac{A + B}{4}. \quad \square$$

**Kết luận.** Chỉ từ một hệ thức lượng giác $(1.1)$ ta thu được sáu hệ thức mới $(1.2)$–$(1.7)$ mà không cần biến đổi lượng giác phức tạp. Hoàn toàn tương tự, từ Bài 2.1 đến Bài 9.1 (cũng như hàng trăm hệ thức lượng giác trong tam giác khác), ta đều có thể tạo ra vô số hệ thức mới bằng cách chọn bộ hệ số $k_{ij}, \lambda_i$ thỏa mãn $(*)$. *(Kì sau đăng tiếp)*
