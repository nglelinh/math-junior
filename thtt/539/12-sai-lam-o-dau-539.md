---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 535 (Lời giải đã đúng chưa?) & Giá trị nào?"
slug: "12-sai-lam-o-dau-539"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 539
month: 5
year: 2022
magazine_pages: "47"
pages: "47"
lang: vi
permalink: /thtt/539/12-sai-lam-o-dau-539/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/539/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Lời giải đã đúng chưa? *(Đề đăng trên TH&TT số 535, tháng 1/2022)*

**Phân tích sai lầm.** Trong lời giải, học sinh đã chưa xét xem trên đoạn $[-4\pi; 6\pi]$ hai họ nghiệm $\dfrac{k2\pi}{5}$ và $\dfrac{\pi}{7} + \dfrac{l2\pi}{7}$ có nghiệm trùng nhau không và có nghiệm nào có dạng $m\pi$ ($m \in \mathbb{Z}$) cần loại không? Phương án học sinh chọn không phải phương án đúng.

**Lời giải đúng cần bổ sung:**
- *Kiểm tra nghiệm trùng:* Giả sử $\dfrac{\pi}{7} + \dfrac{l2\pi}{7} = \dfrac{k2\pi}{5} \Leftrightarrow 14k = 5 + 10l$, vô lí vì vế trái chẵn, vế phải lẻ. Vậy hai họ nghiệm không có nghiệm trùng nhau.
- *Loại các nghiệm dạng $m\pi$ ($m \in \mathbb{Z}$):*
  - Với $x = \dfrac{k2\pi}{5} \in [-4\pi; 6\pi]$ và $x \ne m\pi$: $k \in \{-10; -9; \dots; 15\} \setminus \{-10; -5; 0; 5; 10; 15\}$. Các giá trị bị loại là $-4\pi, -2\pi, 0, 2\pi, 4\pi, 6\pi$ (tổng là $6\pi$).
  - Với $x = \dfrac{\pi}{7} + \dfrac{l2\pi}{7} \in [-4\pi; 6\pi]$ và $x \ne m\pi$: $l \in \{-14; -13; \dots; 20\} \setminus \{-11; -4; 3; 10; 17\}$. Các giá trị bị loại là $-3\pi, -\pi, \pi, 3\pi, 5\pi$ (tổng là $5\pi$).

Khi đó tổng các nghiệm thỏa mãn là:
$$S = \left[\sum_{k=-10}^{15} \frac{k2\pi}{5} - 6\pi\right] + \left[\sum_{l=-14}^{20} \left(\frac{\pi}{7} + \frac{l2\pi}{7}\right) - 5\pi\right] = 50\pi.$$
Vậy phương án chọn là **C**.

*Nhận xét:* Ghi nhận ba bạn Lê Ngô Nhật Huy (Bến Tre), Trần Thị Thanh Thư và Nguyễn Thị Khánh Linh (Thừa Thiên Huế) phát hiện đúng sai lầm. — *KIHIVI*

## Giá trị nào?

**Bài toán.** *Cho $\sin\alpha - 2\cos\alpha = 2$. Tính $\sin 2\alpha$.*

**Lời giải của bạn Ngân:**
Đặt $\cos\alpha = t$ với $-1 \le t \le 1$. Do $\sin\alpha - 2\cos\alpha = 2$ nên $\sin\alpha = 2t + 2$. Ta có $-1 \le 2t + 2 \le 1 \Leftrightarrow -\dfrac{3}{2} \le t \le -\dfrac{1}{2}$, suy ra điều kiện $-1 \le t \le -\dfrac{1}{2}$.
Vì $\sin^2\alpha + \cos^2\alpha = 1$ nên $(2t + 2)^2 + t^2 = 1 \Leftrightarrow 5t^2 + 8t + 3 = 0 \Leftrightarrow t = -1$ hoặc $t = -\dfrac{3}{5}$ (thỏa mãn).
- Với $t = -1$: $\cos\alpha = -1 \Rightarrow \sin\alpha = 0 \Rightarrow \sin 2\alpha = 0$.
- Với $t = -\dfrac{3}{5}$: $\cos\alpha = -\dfrac{3}{5} \Rightarrow \sin^2\alpha = \dfrac{16}{25} \Rightarrow \sin\alpha = \pm\dfrac{4}{5}$.
  - Nếu $\sin\alpha = \dfrac{4}{5}$ thì $\sin 2\alpha = 2 \cdot \dfrac{4}{5}\left(-\dfrac{3}{5}\right) = -\dfrac{24}{25}$.
  - Nếu $\sin\alpha = -\dfrac{4}{5}$ thì $\sin 2\alpha = 2\left(-\dfrac{4}{5}\right)\left(-\dfrac{3}{5}\right) = \dfrac{24}{25}$.

Vậy $\sin 2\alpha = 0$ hoặc $\sin 2\alpha = -\dfrac{24}{25}$ hoặc $\sin 2\alpha = \dfrac{24}{25}$.

*Các bạn có tính ra kết quả như của bạn Ngân không?*
*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*
