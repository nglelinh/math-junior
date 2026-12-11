---
layout: thtt_article
title: "Sai lầm ở đâu?: Giải đáp «Ý bạn thế nào?» — Sai ở đâu?"
slug: "11-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Nguyễn Thanh Hải"
issue: 326
month: "08"
year: 2004
magazine_pages: "24"
pages: "24"
lang: vi
permalink: /thtt/326/11-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-sai-lam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp bài: Ý bạn thế nào?

Nhiều bạn đã nhận xét rất đúng: lời giải phạm sai lầm từ bước biến đổi:
$$\lim_{x \to \infty} \frac{x\left(2 + \dfrac{2}{x}\right)}{\sqrt{x^2 + 3x + 3} + \sqrt{x^2 + x + 1}} = \lim_{x \to \infty} \frac{\left(2 + \dfrac{2}{x}\right)}{\sqrt{\dfrac{x^2 + 3x + 3}{x^2}} + \sqrt{\dfrac{x^2 + x + 1}{x^2}}}. \quad (!)$$

*Lí do:* Bạn học sinh đó đã đưa một số thực vào căn bậc hai vì đã công nhận $\sqrt{x^2} = x$ (?), mặc dù chưa biết dấu của $x$ như thế nào. Từ đó đưa ra kết quả thiếu chính xác.

**Lời giải đúng.** Biến đổi:
$$\lim_{x \to \infty}\left(\sqrt{x^2 + 3x + 3} - \sqrt{x^2 + x + 1}\right) = \lim_{x \to \infty} \frac{x\left(2 + \dfrac{2}{x}\right)}{|x|\left(\sqrt{1 + \dfrac{3}{x} + \dfrac{3}{x^2}} + \sqrt{1 + \dfrac{1}{x} + \dfrac{1}{x^2}}\right)}.$$

Suy ra:
$$\lim_{x \to +\infty}\left(\sqrt{x^2 + 3x + 3} - \sqrt{x^2 + x + 1}\right) = 1,$$
$$\lim_{x \to -\infty}\left(\sqrt{x^2 + 3x + 3} - \sqrt{x^2 + x + 1}\right) = -1.$$

*Nhận xét (Ngọc Hiển):* Khen ngợi các bạn *Nguyễn Thị Vân Anh* (Thanh Hóa), *Lưu Văn Cường* (Quảng Nam), *Mai Thị Quy* (Quảng Ngãi), *Nguyễn Thị Kim Phụng* (Bình Định), *Đinh Ngọc Thạch* (Vũng Tàu).

## Sai ở đâu?

**Bài toán:** Giải phương trình $\sqrt{x - 1} + \sqrt{2x - 1} = 5$ $(1)$.

**Lời giải như sau:**
- ĐK: $x \ge 1$ $(*)$.
- Đặt $U = \sqrt{x - 1} \ge 0$ và $V = \sqrt{2x - 1} \ge 0$. Từ đó ta có hệ phương trình:
$$\begin{cases} U + V = 5 & (2) \\ V^2 - 2U^2 = 1. & (3) \end{cases}$$
- Từ $(2)$ rút $U$ theo $V$ rồi thế vào $(3)$ ta được $V^2 - 2(5 - V)^2 = 1$ hay $V^2 - 20V + 51 = 0$.
- Giải phương trình này ta được 2 nghiệm $V_1 = 17$ và $V_2 = 3$ đều là số dương. Từ đó tính được $x_1 = 145$ và $x_2 = 5$ đều thỏa mãn $(*)$.
- Vậy phương trình đã cho có hai nghiệm $x_1 = 145, x_2 = 5$.

*Bạn hãy phát hiện xem lời giải trên sai ở đâu?*

*NGUYỄN THANH HẢI (GV THCS Nam Cường, Nam Trực, Nam Định)*
