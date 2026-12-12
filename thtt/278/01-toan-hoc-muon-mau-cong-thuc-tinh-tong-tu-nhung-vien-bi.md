---
layout: thtt_article
title: "Công thức tính tổng từ những viên bi"
slug: "01-toan-hoc-muon-mau-cong-thuc-tinh-tong-tu-nhung-vien-bi"
section: "Toán học muôn màu"
author: "GALLERY"
issue: 278
month: "08"
year: 2000
magazine_pages: "Bìa 2"
pages: "Bìa 2"
lang: vi
permalink: /thtt/278/01-toan-hoc-muon-mau-cong-thuc-tinh-tong-tu-nhung-vien-bi/
---

Khi gặp những phép tính tổng như $A = 1 + 2 + 3 + \dots + 10$, cách biểu diễn bằng những viên bi theo truyền thống toán học Hy Lạp cổ đại giúp hình dung công thức một cách trực quan.

- Xếp các viên bi thành hình chữ nhật $6 \times 7$ rồi dùng băng giấy ngăn đôi theo đường bậc thang (Hình 1), ta thấy ngay:

$$1 + 2 + 3 + 4 + 5 + 6 = \frac{1}{2} \cdot 6(6 + 1) = \frac{42}{2} = 21.$$

Từ đó tổng quát hóa thành công thức tính tổng:

$$1 + 2 + 3 + \dots + n = \frac{1}{2}n(n + 1).$$

Hình ảnh trực quan giúp dễ nhớ công thức và gợi ý ngay cách chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/bia2-hinh-1-tam-giac.svg' | relative_url }}" alt="Hình 1: Xếp bi minh họa công thức tổng 1 + 2 + ... + n">
  <figcaption>Hình 1</figcaption>
</figure>

## Dành cho bạn đọc

1. Hình 2 gợi cho bạn công thức gì? Bạn có cách xếp bi nào khác để tìm được công thức đó không?
2. Hỏi tương tự đối với Hình 3.

Năm phần thưởng dành cho các bạn gửi bài sớm và có ý tưởng hay.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/bia2-hinh-2-hinh-vuong.svg' | relative_url }}" alt="Hình 2: Xếp bi hình vuông theo các lớp hình chữ L">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/278/figures/bia2-hinh-3-chia-nhom.svg' | relative_url }}" alt="Hình 3: Biến đổi hình vuông bi thành hai nhóm hình vuông">
  <figcaption>Hình 3</figcaption>
</figure>

## Giải đáp: Từ định lí Ơle đến năm "của hiếm"

Từ định lí Ơle cho khối đa diện đều có $D$ đỉnh, $C$ cạnh, $M$ mặt, với $C_{\text{đ}} \cdot D = 2C$ và $C_m \cdot M = 2C$, ta thu được:

$$\frac{1}{C_{\text{đ}}} + \frac{1}{C_m} = \frac{D + M}{2C} = \frac{C + 2}{2C} = \frac{1}{C} + \frac{1}{2}.$$

Nếu $C_{\text{đ}}, C_m > 3$ thì $\dfrac{1}{C_{\text{đ}}} + \dfrac{1}{C_m} \le \dfrac{1}{4} + \dfrac{1}{4} = \dfrac{1}{2}$, mâu thuẫn. Vì $C_{\text{đ}}, C_m \ge 3$ nên $C_{\text{đ}} = 3$ hoặc $C_m = 3$. Khi $C_{\text{đ}} = 3$ thì $\dfrac{1}{C_m} = \dfrac{1}{C} + \dfrac{1}{6}$, suy ra $3 \le C_m \le 5$; tương tự khi $C_m = 3$ ta có $3 \le C_{\text{đ}} \le 5$. Từ đó suy ra đúng 5 loại khối đa diện đều.

Phần thưởng được trao cho 5 bạn: *Đỗ Đức Lân* (Bắc Ninh); *Hoàng Khắc Ngân* (ĐHSP Huế); *Đặng Quang Huy* (Đà Nẵng); *Vũ Thiện Phúc* (Tp Nam Định); *Chu Thị Bích* (Hưng Yên).

*GALLERY*
