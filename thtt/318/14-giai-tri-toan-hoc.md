---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Sắp xếp số theo vòng tròn» — Cô gái Thụy Sĩ đố bạn"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Hồng Quang, Nguyễn Hồng Hà"
issue: 318
month: "12"
year: 2003
magazine_pages: "23"
pages: "23"
lang: vi
permalink: /thtt/318/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/photos/banner-giai-tri.webp' | relative_url }}" alt="Chuyên mục Giải trí toán học">
</figure>

## Giải đáp bài: SẮP XẾP SỐ THEO VÒNG TRÒN

*(Dựa theo bạn Hoàng Minh Đức, 10T, THPT NK Hà Tĩnh, Hà Tĩnh).*

Giả sử cách sắp xếp số như hình bên thỏa mãn yêu cầu bài toán.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/gtth-vong-tron-tong-quat.svg' | relative_url }}" alt="Vòng tròn sắp xếp 12 số a1 đến a12">
  <figcaption>Sơ đồ vòng tròn 12 số $a_1, a_2, \dots, a_{12}$</figcaption>
</figure>

Theo giả thiết có:
$$\begin{cases}
a_1^2 \equiv a_2 a_{12} \pmod{13} \\
a_2^2 \equiv a_1 a_3 \pmod{13} \\
a_{12}^2 \equiv a_1 a_{11} \pmod{13}
\end{cases} \Rightarrow a_2 a_{12} \equiv a_3 a_{11} \pmod{13}.$$
Tương tự ta có:
$$a_1^2 \equiv a_2 a_{12} \equiv a_3 a_{11} \equiv a_4 a_{10} \equiv a_5 a_9 \equiv a_6 a_8 \equiv a_7^2 \pmod{13}.$$
Vậy $a_1^2 - a_7^2 \equiv 0 \pmod{13}$, suy ra $a_1 + a_7 \equiv 0 \pmod{13} \Rightarrow a_1 + a_7 = 13$. Lập luận tương tự sẽ có: $a_i + a_{i+6} = 13$ ($i = 1, 2, 3, 4, 5, 6$).

Xếp số $1$ vào một vị trí bất kì, giả sử $a_1 = 1$, lúc đó $a_7 = 12$. Trong biểu thức $b^2 - ac$, với $b = 1$, ta có các cặp $(a, c)$ thỏa mãn đề bài là $(2, 7)$, $(3, 9)$, $(4, 10)$, $(5, 8)$, $(6, 11)$. Cũng từ giả thiết $a_i + a_{i+6} = 13$ nên có thể giả sử $a_4 = 5$, $a_{10} = 8$.

Lại có $a_2^2 \equiv a_1 a_3 \pmod{13}$ và $a_3^2 \equiv a_2 a_4 \pmod{13}$ suy ra $a_1 a_4 \equiv a_2 a_3 \pmod{13}$ $(1)$. Nhận thấy $a_1 a_4 \equiv 5 \pmod{13}$ nên cặp $(a_2, a_3)$ có thể là $(2, 9)$; $(3, 6)$; $(11, 4)$; $(7, 10)$. Với hai cặp $(11, 4)$ và $(7, 10)$ có $2$ cách xếp như hình 1, 2 (hai hình coi là một nghiệm nếu hình này quay quanh tâm được hình kia).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/figures/gtth-vong-tron-hinh-1-2.svg' | relative_url }}" alt="Hình 1 và Hình 2 — Hai cách sắp xếp 12 số theo vòng tròn">
  <figcaption>Hình 1 và Hình 2</figcaption>
</figure>

Lấy đối xứng qua trục thẳng đứng của hình 1 và hình 2 ta được $2$ nghiệm nữa.

Với $2$ cặp $(2, 9)$ và $(3, 6)$ ta có $4$ nghiệm nữa.

**Nhận xét.** Các bạn sau cũng có lời giải đúng và gọn: Đinh Văn Thanh (10T2, THPT Hà Nội – Amsterdam, Hà Nội); Văn Đình Lâm (10T, THPT chuyên Nguyễn Tất Thành, Yên Bái); Nguyễn Quang Huy (10A10, THPT chuyên Vĩnh Phúc, Vĩnh Phúc); Lưu Như Hòa (11 Toán, THPT Hoàng Văn Thụ, Hòa Bình); Nguyễn Trung Thảo (10A3, THPT chuyên Lương Thế Vinh, Biên Hòa, Đồng Nai).

*HỒNG QUANG*

---

## CÔ GÁI THỤY SĨ ĐỐ BẠN

Cô gái Thụy Sĩ này muốn nhờ bạn cắt miếng bìa bên tay phải của cô thành hai phần, sao cho có thể ghép lại thành hình lá cờ Thụy Sĩ ở bên tay trái (hình chữ thập màu trắng ở giữa là chỗ khuyết). Lưu ý rằng vết cắt phải theo các cạnh của các ô vuông trên miếng bìa. Tiếp theo, cô gái còn muốn nhờ các bạn cắt lá cờ bên tay trái thành hai phần, sao cho có thể ghép lại thành một hình chữ nhật kích thước $5 \times 6$. Bạn có thể thực hiện nhanh yêu cầu của cô gái đó không?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/318/photos/co-gai-thuy-si.webp' | relative_url }}" alt="Minh họa Cô gái Thụy Sĩ cầm miếng bìa ô vuông và lá cờ Thụy Sĩ">
  <figcaption>Cô gái Thụy Sĩ đố bạn</figcaption>
</figure>

*NGUYỄN HỒNG HÀ (Hà Nội)*
