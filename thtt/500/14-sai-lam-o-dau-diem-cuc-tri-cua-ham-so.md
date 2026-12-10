---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 496 & Điểm cực trị của hàm số!"
slug: "14-sai-lam-o-dau-diem-cuc-tri-cua-ham-so"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nhóm tác giả: Hoàng Trung Dũng, Lê Quang Vũ, Chu Đức Minh, Lê Thế Thông"
issue: 500
month: 2
year: 2019
magazine_pages: "47"
lang: vi
permalink: /thtt/500/14-sai-lam-o-dau-diem-cuc-tri-cua-ham-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Sai ở đâu? Sửa cho đúng?

*(Đề đăng trên TH&TT số 496, tháng 10 năm 2018)*

**Phân tích và đáp án.** Gọi $H$ là trung điểm của $CD$, do các tam giác $ACD$ và $BCD$ vuông cân tại $A$ nên $AH = BH = \dfrac{\sqrt{2}}{2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-14-h1.svg' | relative_url }}" alt="Hình minh họa tứ diện ABCD">
  <figcaption>Tứ diện $ABCD$ với $H$ là trung điểm $CD$</figcaption>
</figure>

Để tồn tại tứ diện $ABCD$ thì ta phải có:
$$0 < AB < AH + BH \quad \text{hay} \quad 0 < 2x < \sqrt{2} \Leftrightarrow 0 < x < \frac{\sqrt{2}}{2}.$$

Vậy diện tích toàn phần của tứ diện $ABCD$ không thể đạt giá trị lớn nhất.

Như vậy lời giải đã đưa ra không đúng trong việc xác định điều kiện của $x$ ($0 < x < 1$), dẫn tới kết luận diện tích toàn phần của tứ diện $ABCD$ đạt giá trị lớn nhất khi $x = \dfrac{\sqrt{2}}{2}$ là sai.

**Nhận xét.** Một số bạn đã phát hiện không đúng sai lầm và đưa ra lời giải sai. Tuy nhiên đa số các bạn đều phát hiện đúng sai lầm và gửi bài giải sớm đến Tòa soạn:

**Thừa Thiên Huế:** *Nguyễn Thị Bảo Ngọc*, *Nguyễn Ái Huyền Trang*, *Lê Thị Minh Thùy*, *Phạm Bá Hoàng*, 10 Toán 1; *Hồ Ngọc Hùng*, *Nguyễn Đức Phát*, *Trần Thị Mỹ Linh*, *Nguyễn Lê Hoàng Phương*, 10 Toán 2; *Đỗ Trung Thái*, *Lê Như Minh*, *Nguyễn Đình Thông*, 12 Toán 2, THPT chuyên Quốc học Huế, TP. Huế.

*KIHIVI*

---

## Điểm cực trị của hàm số!

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/ill-diem-cuc-tri.webp' | relative_url }}" alt="Minh họa Điểm cực trị của hàm số">
</figure>

Trong giờ kiểm tra bài cũ môn Toán, thầy giáo *Hoàng Trung Dũng* đưa ra bài toán:

*Tìm các điểm cực trị của hàm số $f(x) = 2\sin 2x - 3$* *(bản in ghi $f(x) = 2\sin x - 3$)*.

Hai bạn học sinh lên bảng trình bày hai cách giải với hai đáp số như sau:

**Cách 1.** Ta có: $f'(x) = 4\cos 2x$;
$$f'(x) = 0 \Leftrightarrow 4\cos 2x = 0 \Leftrightarrow 2x = \frac{\pi}{2} + k\pi \Leftrightarrow x = \frac{\pi}{4} + k\frac{\pi}{2}, \; k \in \mathbb{Z}.$$
$$f''(x) = -8\sin 2x = \begin{cases} -8 & \text{với } x = \dfrac{\pi}{4} + k\pi, \\ 8 & \text{với } x = -\dfrac{\pi}{4} + k\pi. \end{cases}$$

Vậy hàm số đạt cực đại tại $x = \dfrac{\pi}{4} + k\pi$, $k \in \mathbb{Z}$, hàm số đạt cực tiểu tại $x = -\dfrac{\pi}{4} + k\pi$, $k \in \mathbb{Z}$.

**Cách 2.** Đặt $t = \sin 2x$, $-1 \le t \le 1$. Khi đó
$$f(t) = 2t - 3.$$
Ta có: $f'(t) = 2 > 0$. Suy ra hàm số $f(t)$ đồng biến trên $[-1; 1]$. Kéo theo hàm số $f(t)$ không có cực trị. Do đó hàm số $f(x)$ không có cực trị.

*Theo bạn thì cách giải nào đúng? Và chỉ ra chỗ sai trong cách còn lại.*

*Nhóm tác giả:* **HOÀNG TRUNG DŨNG – LÊ QUANG VŨ – CHU ĐỨC MINH – LÊ THẾ THÔNG**
