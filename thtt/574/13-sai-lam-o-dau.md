---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 570 & Kết quả có đúng không?"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Thanh Giang"
issue: 574
month: 4
year: 2025
magazine_pages: "47, 45"
lang: vi
permalink: /thtt/574/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/574/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### GIẢI ĐÁP: KẾT QUẢ NÀO
*(Đề đăng trên TH&TT số 570, tháng 12 năm 2024)*

**Phân tích sai lầm.** Tồn tại duy nhất góc $\alpha$ thỏa mãn $\cos\alpha = \dfrac{1}{3}$ và $-\dfrac{\pi}{2} < \alpha < 0$. Do đó $\sin\left(2\alpha - \dfrac{\pi}{3}\right)$ chỉ có duy nhất một giá trị. Bạn Hà kết luận rằng $\cos 2\alpha = \pm\dfrac{7}{9}$ là không đúng.

Vì $-\dfrac{\pi}{2} < \alpha < 0$ và
$$\cos\left(-\frac{\pi}{2}\right) = 0 < \cos\alpha = \frac{1}{3} < \cos\left(-\frac{\pi}{4}\right) = \frac{\sqrt{2}}{2}$$
nên $-\dfrac{\pi}{2} < \alpha < -\dfrac{\pi}{4}$, dẫn tới $-\pi < 2\alpha < -\dfrac{\pi}{2}$. Vì thế $\cos 2\alpha < 0$. Ta tính được $\cos 2\alpha = -\dfrac{7}{9}$.

**Lời giải đúng 1.** Vì $-\dfrac{\pi}{2} < \alpha < 0$ nên $\sin\alpha < 0$.
Do đó: $\sin\alpha = -\sqrt{1 - \cos^2\alpha} = -\dfrac{2\sqrt{2}}{3}$. Suy ra:
$$\sin 2\alpha = 2\sin\alpha\cos\alpha = 2 \cdot \left(-\frac{2\sqrt{2}}{3}\right) \cdot \frac{1}{3} = -\frac{4\sqrt{2}}{9}.$$
Ta lại có:
$$\cos^2 2\alpha = 1 - \sin^2 2\alpha = 1 - \left(-\frac{4\sqrt{2}}{9}\right)^2 = \frac{49}{81}.$$
Vì $-\dfrac{\pi}{2} < \alpha < 0$ và $\cos\left(-\dfrac{\pi}{2}\right) = 0 < \cos\alpha = \dfrac{1}{3} < \cos\left(-\dfrac{\pi}{4}\right) = \dfrac{\sqrt{2}}{2}$ nên $-\dfrac{\pi}{2} < \alpha < -\dfrac{\pi}{4}$, dẫn tới $-\pi < 2\alpha < -\dfrac{\pi}{2}$.
Vì thế $\cos 2\alpha < 0$. Suy ra $\cos 2\alpha = -\dfrac{7}{9}$. Vậy
$$\sin\left(2\alpha - \frac{\pi}{3}\right) = \sin 2\alpha\cos\frac{\pi}{3} - \cos 2\alpha\sin\frac{\pi}{3} = -\frac{4\sqrt{2}}{9} \cdot \frac{1}{2} + \frac{7}{9} \cdot \frac{\sqrt{3}}{2} = -\frac{4\sqrt{2} - 7\sqrt{3}}{18}.$$

**Lời giải đúng 2.** Ta có:
$$\cos 2\alpha = 2\cos^2\alpha - 1 = 2 \cdot \left(\frac{1}{3}\right)^2 - 1 = -\frac{7}{9}.$$
Vì $-\dfrac{\pi}{2} < \alpha < 0$ nên $\sin\alpha < 0$. Do đó: $\sin\alpha = -\sqrt{1 - \cos^2\alpha} = -\dfrac{2\sqrt{2}}{3}$.
Suy ra:
$$\sin 2\alpha = 2\sin\alpha\cos\alpha = 2 \cdot \left(-\frac{2\sqrt{2}}{3}\right) \cdot \frac{1}{3} = -\frac{4\sqrt{2}}{9}.$$
Vậy:
$$\sin\left(2\alpha - \frac{\pi}{3}\right) = \sin 2\alpha\cos\frac{\pi}{3} - \cos 2\alpha\sin\frac{\pi}{3} = -\frac{4\sqrt{2}}{9} \cdot \frac{1}{2} + \frac{7}{9} \cdot \frac{\sqrt{3}}{2} = -\frac{4\sqrt{2} - 7\sqrt{3}}{18}.$$

*Nhận xét.* Hoan nghênh bạn Nguyễn Hùng Cường (TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng. *(KIHIVI)*

---

### KẾT QUẢ CÓ ĐÚNG KHÔNG?

Trong đề kiểm tra có bài toán: *Cho một đa giác đều có $18$ đỉnh nội tiếp trong một đường tròn tâm $O$. Gọi $X$ là tập hợp các tam giác có các đỉnh là đỉnh của đa giác trên. Tính xác suất để chọn được một tam giác từ tập $X$ là tam giác cân nhưng không phải là tam giác đều.*

**Bạn Hoàng đưa ra lời giải bài toán như sau:**
- Số tam giác có $3$ đỉnh là đỉnh của đa giác đều $18$ cạnh là $n(\Omega) = C_{18}^3$.
- Gọi $A$ là biến cố "Chọn được một tam giác cân mà không phải tam giác đều".
- Xét đỉnh $A_1$ của đa giác đều $A_1A_2\dots A_{18}$, ta có thể chọn được $8$ cặp đỉnh (mỗi cặp đỉnh đối xứng nhau qua $OA_1$) để cùng với đỉnh $A_1$ tạo được $8$ tam giác cân có đỉnh $A_1$ (trong số đó có $1$ tam giác đều).
- Số tam giác cân (không đều) là $8 - 1 = 7$.
- Với các đỉnh còn lại từ $A_2, A_3, \dots, A_{18}$ thì cũng cho ta kết quả tương tự.
- Vậy số tam giác cân (không đều) là $18 \cdot 7 = 126$ hay $n(A) = 126$.
- Do vậy:
  $$P(A) = \frac{n(A)}{n(\Omega)} = \frac{126}{C_{18}^3} = \frac{21}{136}.$$

**Theo em lời giải của Hoàng kết quả có đúng không?**

*Nguyễn Thanh Giang (Trường THPT chuyên Hưng Yên)*
