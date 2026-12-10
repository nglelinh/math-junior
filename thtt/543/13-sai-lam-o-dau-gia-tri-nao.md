---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 539 (Giá trị nào?) & Lời giải có đúng không?"
slug: "13-sai-lam-o-dau-gia-tri-nao"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Trần Đức Phương"
issue: 543
month: 9
year: 2022
magazine_pages: "47"
lang: vi
permalink: /thtt/543/13-sai-lam-o-dau-gia-tri-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/543/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Giá trị nào? *(Đề đăng trên TH&TT số 539, tháng 5 năm 2022)*

### Phân tích sai lầm
Sau khi tìm ra $\cos\alpha$, bạn Ngân đã thay vào $\sin^2\alpha + \cos^2\alpha = 1$ để tìm ra $\sin\alpha$. Tuy nhiên bạn Ngân không thử lại $\cos\alpha, \sin\alpha$ vừa tìm được vào đẳng thức $\sin\alpha - 2\cos\alpha = 2$ của đề bài.

Ta thấy $\cos\alpha = -\dfrac{3}{5}$, $\sin\alpha = -\dfrac{4}{5}$ không thỏa mãn $\sin\alpha - 2\cos\alpha = 2$ nên trường hợp thứ ba phải loại.

Ta có thể thay $t$ vào $\cos\alpha = t$, $\sin\alpha = 2t + 2$ để tìm ra $\cos\alpha, \sin\alpha$.

### Lời giải đúng
Đặt $\cos\alpha = t$ với $-1 \le t \le 1$. Do $\sin\alpha - 2\cos\alpha = 2$ nên $\sin\alpha = 2t + 2$. Ta có:
$$-1 \le 2t + 2 \le 1 \iff -\frac{3}{2} \le t \le -\frac{1}{2}.$$
Suy ra điều kiện của $t$ là $-1 \le t \le -\dfrac{1}{2}$.

Vì $\sin^2\alpha + \cos^2\alpha = 1$ nên:
$$(2t + 2)^2 + t^2 = 1 \iff 5t^2 + 8t + 3 = 0 \iff t = -1 \text{ hoặc } t = -\frac{3}{5} \quad \left(\text{thỏa mãn điều kiện } -1 \le t \le -\frac{1}{2}\right).$$

- Với $t = -1$ thì $\cos\alpha = -1$, $\sin\alpha = 2t + 2 = 0$ nên $\sin 2\alpha = 2\sin\alpha\cos\alpha = 0$.
- Với $t = -\dfrac{3}{5}$ thì $\cos\alpha = -\dfrac{3}{5}$, $\sin\alpha = 2t + 2 = \dfrac{4}{5}$ nên $\sin 2\alpha = 2\cdot\dfrac{4}{5}\cdot\left(-\dfrac{3}{5}\right) = -\dfrac{24}{25}$.

Vậy $\sin 2\alpha = 0$ hoặc $\sin 2\alpha = -\dfrac{24}{25}$.

*Nhận xét.* Hoan nghênh các bạn sau đã phát hiện được sai lầm và đưa ra lời giải đúng: **Thừa Thiên Huế:** Đặng Quỳnh Bảo Uyên, Nguyễn Thị Nhật Thảo (11 Toán 2, THPT chuyên Quốc học Huế); **Bến Tre:** Lê Ngô Nhật Huy (111A, khu phố 1, đường Hùng Vương, phường 7, TP. Bến Tre); **Bình Định:** Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn).

*KIHIVI*

---

## Lời giải có đúng không?

**BÀI TOÁN.** *Cho $\cos 2x = \dfrac{4}{5}$ và $0 < x < \dfrac{3\pi}{4}$. Tính $\tan x$.*

*Một học sinh đã giải bài toán như sau:*

Ta có $\tan^2 x = \dfrac{1 - \cos 2x}{1 + \cos 2x}$. Khi đó, với $\cos 2x = \dfrac{4}{5}$ ta được:
$$\tan^2 x = \frac{1 - \dfrac{4}{5}}{1 + \dfrac{4}{5}} = \frac{1}{9}.$$
Mà $0 < x < \dfrac{3\pi}{4}$, vậy $\tan x = \pm\dfrac{1}{3}$.

**Theo em lời giải trên có đúng không? Hãy đề xuất một số hướng giải quyết bài toán.**

*TRẦN ĐỨC PHƯƠNG (GV THPT Giao Thủy, Nam Định)*
