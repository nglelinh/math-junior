---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp «1 = 0!» & Số hạng tổng quát của dãy số!"
slug: 15-sai-lam-o-dau-so-hang-tong-quat-cua-day-so
section: "Sai lầm ở đâu?"
author: "Kihivi & Phạm Quang Hưng (GV THPT chuyên Thái Bình)"
issue: 475
month: "01"
year: 2017
magazine_pages: "39"
pages: [41]
lang: vi
permalink: /thtt/475/15-sai-lam-o-dau-so-hang-tong-quat-cua-day-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/475/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: $1 = 0$! *(Đề đăng trên TH&TT số 471, tháng 9 năm 2016)*

**Phân tích sai lầm.** Bạn học sinh đã áp dụng sai định lý: *Nếu $\lim u_n = a,\; \lim v_n = b$ ($a, b$ hữu hạn) thì $\lim(u_n + v_n) = \lim u_n + \lim v_n = a + b$.* Định lý này chỉ đúng cho tổng **hữu hạn** số hạng (số số hạng cố định, không phụ thuộc $n$).

Trong bài toán, $\lim\underbrace{\left(\dfrac{1}{n} + \dfrac{1}{n} + \dots + \dfrac{1}{n}\right)}_{n \text{ số hạng}}$ có số số hạng tăng ra vô cực theo $n$, nên không được tách thành $\lim\dfrac{1}{n} + \lim\dfrac{1}{n} + \dots + \lim\dfrac{1}{n} = 0$. Chính bước biến đổi sai này dẫn tới nghịch lý $1 = 0$.

*Nhận xét (Kihivi):* Các bạn phát hiện đúng sai lầm: Đinh Châu Anh (THPT Hồ Xuân Hương, Hà Nội), Triệu Ninh Ngân và Nguyễn Thị Phương Oanh (THPT Dương Quảng Hàm, Hưng Yên), Lê Minh Quân (THPT chuyên Nguyễn Bỉnh Khiêm, Vĩnh Long).

## Đề kì này: Số hạng tổng quát của dãy số!

**Bài toán.** Cho dãy số $\{u_n\}$ thỏa mãn:
$$\begin{cases} u_1 = \dfrac{\sqrt{3}}{3} \\ u_n = \dfrac{u_{n-1} + 2 - \sqrt{3}}{1 + (\sqrt{3} - 2)u_{n-1}}, \quad n = 2, 3, \dots \end{cases}$$
Tìm số hạng tổng quát $u_n$.

**Lời giải đề xuất.** Ta có:
$$\tan\frac{\pi}{6} = \tan\left(2 \cdot \frac{\pi}{12}\right) = \frac{2\tan\dfrac{\pi}{12}}{1 - \tan^2\dfrac{\pi}{12}} = \frac{1}{\sqrt{3}}$$
$$\iff \tan^2\frac{\pi}{12} + 2\sqrt{3}\tan\frac{\pi}{12} - 1 = 0 \iff \tan\frac{\pi}{12} = 2 - \sqrt{3}.$$
Khi đó $u_1 = \dfrac{\sqrt{3}}{3} = \tan\dfrac{\pi}{6}$,
$$u_2 = \frac{\tan\dfrac{\pi}{6} + \tan\dfrac{\pi}{12}}{1 - \tan\dfrac{\pi}{6}\tan\dfrac{\pi}{12}} = \tan\left(\frac{\pi}{6} + \frac{\pi}{12}\right), \qquad u_3 = \tan\left(\frac{\pi}{6} + 2 \cdot \frac{\pi}{12}\right).$$
Bằng quy nạp chứng minh được:
$$u_n = \tan\left(\frac{\pi}{6} + (n - 1)\frac{\pi}{12}\right), \quad \forall n \ge 1.$$

*Các bạn có nhận xét gì về bài toán và lời giải trên?*
*— Phạm Quang Hưng (GV THPT chuyên Thái Bình)*
