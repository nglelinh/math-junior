---
layout: thtt_article
title: "Phương trình có nghiệm duy nhất? & Giải đáp bài «Sao không có điểm?»"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Phạm Thị Thành (Hà Nội), Ngọc Hiển"
issue: 373
month: "07"
year: 2008
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/373/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Phương trình có nghiệm duy nhất?

Một bài toán có nội dung: *Giải phương trình*

$$\lg(x + 10) + \frac{1}{2}\lg x^2 = 2 - \lg 4. \tag{1}$$

Lời giải bài toán này được một học sinh đề xuất như sau:

> Điều kiện $x > -10$. Khi đó
>
> $$(1) \Leftrightarrow \lg(x + 10) + \lg x = 2 - \lg 4 \Leftrightarrow \lg x(x + 10) = \lg\frac{10^2}{4}$$
>
> $$\Leftrightarrow x(x + 10) = 25 \Leftrightarrow x^2 + 10x - 25 = 0.$$
>
> Suy ra $x = -5 \pm 5\sqrt{2}$. Do $x > -10$ chọn được $x = -5 + 5\sqrt{2}$.
>
> Vậy phương trình đã cho có nghiệm duy nhất $x = -5 + 5\sqrt{2}$.

Bạn hãy cho biết ý kiến của mình về lời giải của bạn học sinh trên. Còn cách giải của bạn như thế nào?

*Phạm Thị Thành (Hà Nội)*

## Giải đáp bài: Sao không có điểm?

*(Đề đăng trên THTT số 369, tháng 3/2008)*

Chúng ta đều thấy rằng lời giải của Nam không đúng vì bạn ấy đã sử dụng công thức sai sau: $a^{b^c} = (a^b)^c$ (!).

Rõ ràng trong hầu hết các trường hợp thì $a^{b^c} \ne (a^b)^c$. Khi đặt $t = 2^{\sqrt[12]{\sin x}}$ thì $t^3 \ne 2^{\sqrt[4]{\sin x}}$ và $t^2 \ne 2^{\sqrt[6]{\sin x}}$. Vì thế các phép biến đổi tiếp theo là hoàn toàn sai lầm.

**Có thể giải lại bài toán đó như sau:**

Điều kiện $0 \le \sin x \le 1$. Đặt $t = \sqrt[12]{\sin x}$ ($t \ge 0$). Bất phương trình đã cho trở thành

$$2^t + 2^{t^3} \le 2 \cdot 2^{t^2}. \tag{1}$$

Sử dụng bất đẳng thức Cauchy ta thấy

$$2^t + 2^{t^3} \ge 2\sqrt{2^{t + t^3}} \ge 2\sqrt{2^{2t^2}} = 2 \cdot 2^{t^2}. \tag{2}$$

Từ $(1)$ và $(2)$ ta suy ra

$$(1) \Leftrightarrow t = t^3 \Leftrightarrow \left[\begin{array}{l} t = 0 \\ t = 1 \end{array}\right. \Leftrightarrow \left[\begin{array}{l} \sin x = 0 \\ \sin x = 1. \end{array}\right.$$

*Kết luận.* Bất phương trình đã cho có các họ nghiệm là $x = k\pi$; $x = \dfrac{\pi}{2} + 2m\pi$ ($k, m \in \mathbb{Z}$).

**Nhận xét.** Hầu hết các bài gửi về Tòa soạn đều chỉ đúng chỗ sai trong lời giải của Nam, đồng thời đưa ra được lời giải đúng cho bài toán này. Các bạn có đáp án tốt: Trần Văn Hạnh (Hải Dương), Phan Thanh Hải (Hà Nam), Đinh Xuân Lộc (Nam Định), Nguyễn Thanh Tùng (Thanh Hóa), Nguyễn Thị Thúy An (Nghệ An), Trần Quốc Luật (Hà Tĩnh). — *Ngọc Hiển*

## Sách sắp phát hành: Quyển 4 — Tuyển chọn theo chuyên đề Toán học & Tuổi trẻ

Đây là cuốn sách tiếp theo (Quyển 4) thuộc bộ sách *Tuyển chọn theo Chuyên đề Toán học và Tuổi trẻ* bao gồm các bài viết được chọn lọc trên tạp chí THTT. Sách dày khoảng 200 trang, khổ $19 \times 26{,}5\text{ cm}$, giá bìa $38.500\text{ đồng}$, phát hành vào cuối tháng 8 năm 2008.
