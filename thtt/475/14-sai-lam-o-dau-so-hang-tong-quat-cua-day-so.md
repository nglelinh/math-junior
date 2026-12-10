---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp: 1 = 0! & Số hạng tổng quát của dãy số!"
slug: "14-sai-lam-o-dau-so-hang-tong-quat-cua-day-so"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Phạm Quang Hùng"
issue: 475
month: 1
year: 2017
magazine_pages: "39"
lang: vi
permalink: /thtt/475/14-sai-lam-o-dau-so-hang-tong-quat-cua-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: $1 = 0$!

*(Đề đăng trên TH&TT số 471, tháng 9 năm 2016)*

**Phân tích sai lầm.** Định lý $\lim(u_n + v_n) = \lim u_n + \lim v_n$ chỉ áp dụng cho tổng có **hữu hạn cố định** số hạng. Trong biểu thức $\lim\left(\dfrac{1}{n} + \dfrac{1}{n} + \dots + \dfrac{1}{n}\right)$, số lượng số hạng tăng ra vô cực theo $n$, nên không thể tách thành tổng các giới hạn riêng lẻ. Đó là nguyên nhân dẫn tới kết quả vô lý $1 = 0$.

*KIHIVI*

---

## Số hạng tổng quát của dãy số!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/sec-so-hang-tong-quat.webp' | relative_url }}" alt="Minh họa Số hạng tổng quát của dãy số">
</figure>

**Bài toán.** *Cho dãy số $\{u_n\}$ thỏa mãn:*
$$\begin{cases} u_1 = \dfrac{\sqrt{3}}{3}, \\ u_n = \dfrac{u_{n-1} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)u_{n-1}}, \quad n = 2, 3, \dots \end{cases}$$
*Tìm số hạng tổng quát $u_n$.*

**Lời giải đề nghị.** Ta có $\tan\dfrac{\pi}{6} = \dfrac{2\tan\frac{\pi}{12}}{1 - \tan^2\frac{\pi}{12}} = \dfrac{1}{\sqrt{3}} \Rightarrow \tan\dfrac{\pi}{12} = 2 - \sqrt{3}$.

Khi đó $u_1 = \tan\dfrac{\pi}{6}$, $u_2 = \tan\left(\dfrac{\pi}{6} + \dfrac{\pi}{12}\right)$, $u_3 = \tan\left(\dfrac{\pi}{6} + 2\cdot\dfrac{\pi}{12}\right)$, và quy nạp suy ra:
$$u_n = \tan\left(\frac{\pi}{6} + (n - 1)\cdot\frac{\pi}{12}\right), \quad \forall n \ge 1.$$

*Các bạn có nhận xét gì về bài toán và lời giải trên?*

*PHẠM QUANG HÙNG (GV THPT chuyên Thái Bình)*
