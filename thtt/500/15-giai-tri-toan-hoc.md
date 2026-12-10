---
layout: thtt_article
title: "Giải trí toán học — Mừng Xuân Kỷ Hợi 2019, Giải đáp Đố vui T12.2018 & Đố vui! Ba hình ngôi sao 6 cánh"
slug: "15-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Đào Tam, Lý Văn Toán, Việt Hải & Đan Quỳnh"
issue: 500
month: 2
year: 2019
magazine_pages: "48"
lang: vi
permalink: /thtt/500/15-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/sec-giai-tri-toan-hoc.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Mừng Xuân Kỷ Hợi 2019

Mở đầu chuyên mục ngày Tết Kỷ Hợi 2019 là cặp thơ xướng – họa mừng năm mới: bài xướng của tác giả *Đào Tam* (ĐHSP Vinh, 20/10/2018) ca ngợi tinh thần cần cù, vượt khó, giữ vững kỷ cương và trí tuệ vươn tới thành công trong năm mới; bài họa cùng vần của tác giả *Lý Văn Toán* (ĐHSP Hà Nội, 15/12/2018) tiếp nối khí thế đổi mới tư duy, gắn kết khoa học kỹ thuật, công nghệ xanh và thời đại công nghiệp 4.0.

---

## Giải đáp: Đố vui T12.2018 — Điền số vào hình

**Đề bài.** *Bạn hãy điền các số $1; 2; 3; 4; 6; 8; 9$ vào các vòng tròn trong hình chữ H dưới đây sao cho tích ba số theo hàng ngang bằng tích ba số theo hàng dọc.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-15-h-chu.svg' | relative_url }}" alt="Hình chữ H cần điền 7 số">
</figure>

**Lời giải.** Đặt các chữ thay cho các chữ số $1; 2; 3; 4; 6; 8; 9$ như ở Hình 1 với điều kiện là
$$\text{T}\cdot\text{H}\cdot\text{Ơ} = \text{H}\cdot\text{O}\cdot\text{A} = \text{S}\cdot\text{A}\cdot\text{Y} = k.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-15-h1.svg' | relative_url }}" alt="Hình 1 đặt ẩn theo chữ cái T, H, Ơ, O, A, S, Y">
  <figcaption>Hình 1</figcaption>
</figure>

Từ đó $k^2 \cdot \text{O} = \text{T}\cdot\text{H}\cdot\text{Ơ}\cdot\text{S}\cdot\text{A}\cdot\text{Y}\cdot\text{O} = 1\cdot 2\cdot 3\cdot 4\cdot 6\cdot 8\cdot 9 = 2^7 \cdot 3^4$. Do vế trái có $k^2$ và số mũ của $2$ ở vế phải là số lẻ nên chỉ xảy ra $k^2 \cdot \text{O} = 2(2^3 \cdot 3^2)^2 = 8(2^2 \cdot 3^2)^2$. Do $1 \le \text{O} \le 9$ nên:
- hoặc $\text{O} = 2$ và $k = 2^3 \cdot 3^2$,
- hoặc $\text{O} = 8$ và $k = 2^2 \cdot 3^2$.

Nếu $\text{O} = 8$ và $k = 2^2 \cdot 3^2 = 1 \cdot 4 \cdot 9$ thì $k$ chỉ có một cách viết thành tích của $3$ chữ số phân biệt (loại).

Nếu $\text{O} = 2$ và $k = 2^3 \cdot 3^2 = 72 = 1 \cdot 8 \cdot 9 = 2 \cdot 4 \cdot 9 = 3 \cdot 4 \cdot 6$ thì $k$ có ba cách viết thành tích của $3$ chữ số. Chữ số có mặt trong hai cách viết là $\text{H} = 9$ và $\text{A} = 4$ (hoặc $\text{H} = 4$ và $\text{A} = 9$).

- Lúc $\text{H} = 9$ và $\text{A} = 4$, ta có $\text{T} \cdot 9 \cdot \text{Ơ} = \text{S} \cdot 4 \cdot \text{Y} = 72$ nên $(\text{T}; \text{Ơ}) = (1; 8) = (8; 1)$ và $(\text{S}; \text{Y}) = (3; 6) = (6; 3)$.
- Khi cho $\text{H} = 4$ và $\text{A} = 9$ thì $\text{T} \cdot 4 \cdot \text{Ơ} = \text{S} \cdot 9 \cdot \text{Y} = 72$ nên $(\text{T}; \text{Ơ}) = (3; 6) = (6; 3)$ và $(\text{S}; \text{Y}) = (1; 8) = (8; 1)$.

Trên Hình 2 chỉ ra một nghiệm; khi lấy hình đối xứng với Hình 2 qua trục đối xứng thẳng đứng hoặc trục đối xứng nằm ngang của hình chữ H ta được các nghiệm khác.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-15-h2.svg' | relative_url }}" alt="Hình 2 chỉ ra một nghiệm điền số">
  <figcaption>Hình 2</figcaption>
</figure>

**Nhận xét.**
1) Ngoài cách giải tổng quát trên, bạn *Đỗ Ngọc Ánh*, 10A1, THPT chuyên Nguyễn Thiện Thành, **Trà Vinh** đưa ra cách giải khác có ý tưởng như sau:

Trong các số $1; 2; 3; 4; 6; 8; 9$ có ba số chia hết cho $3$ là $3; 6; 9$. Ta có $6 = 3 \cdot 2$; $9 = 3 \cdot 3$. Như vậy số $6$ và số $3$ phải nằm trong cùng một hàng và số $9$ phải nằm ở hai hàng. Gọi $x$ là số chính giữa thì $9 \cdot x = 6 \cdot 3 = 18$, suy ra $x = 2$. Đến đây ta dễ dàng suy ra các số còn lại.

2) Ngoài bạn *Ánh*, các bạn sau có lời giải đúng:
- **Nghệ An:** *Nguyễn Xuân Khoa*, 8D, THCS Lý Nhật Quang, Đô Lương.
- **Phú Thọ:** *Đỗ Khánh Linh*, *Nguyễn Đức Vinh Quang*, *Triệu Tuấn Anh*, *Nguyễn Xuân Thịnh*, 7A3, THCS Lâm Thao, Lâm Thao.
- **Điện Biên:** *Nguyễn Văn Bản*, THCS Thanh Yên.
- **Bến Tre:** *Lê Ngô Nhật Huy*, 111A, Khu phố 1, Phường 7, TP. Bến Tre.
- **Hà Tĩnh:** *Hồ Giang Châu*, 10T1, THPT chuyên Hà Tĩnh.
- **Thừa Thiên Huế:** *Lê Thị Minh Thùy*, 10 Toán 1; *Hà Phương Hoàng Mai*, 12 Toán 2, THPT chuyên Quốc học Huế; *Trần Đại Bảo Khanh*, 10A7, THPT Hai Bà Trưng, TP. Huế.

*VIỆT HẢI (Hà Nội)*

---

## Đố vui! Ba hình ngôi sao 6 cánh

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/photos/ill-do-vui.webp' | relative_url }}" alt="Minh họa Đố vui">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/500/figures/fig-15-sao-6-canh.svg' | relative_url }}" alt="Hình 1a tấm bìa chữ nhật và Hình 1b ba ngôi sao 6 cánh">
  <figcaption>Hình 1a và Hình 1b</figcaption>
</figure>

Để trang trí nhân dịp năm mới, bạn Toàn có tấm bìa hình chữ nhật với đường chéo bằng hai lần chiều rộng (Hình 1a) và muốn cắt mảnh bìa này thành các mảnh rồi ghép tất cả các mảnh đó với nhau sao cho chúng không chờm lên nhau và khít nhau (không có khe hở giữa hai mảnh kề nhau) để tạo thành ba hình ngôi sao $6$ cánh bằng nhau như Hình 1b. Bạn hãy giúp bạn Toàn cắt ghép hình như thế với số mảnh được cắt ra càng ít càng tốt.

*ĐAN QUỲNH (Hà Nội)*
