---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Giải bài toán 91 – Đề bài toán 93)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-91-93"
section: "Nhiều cách giải cho một bài toán"
author: "Trần Văn Hạnh – Lê Mai – Trần Đức Phương"
issue: 571
month: 1
year: 2025
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/571/nhieu-cach-giai-cho-mot-bai-toan-91-93/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/571/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 91

*Cho $x, y$ là các số thực thỏa mãn $x + y \ne 0$. Chứng minh bất đẳng thức*
$$x^2 + y^2 + \left(\frac{xy + 1}{x + y}\right)^2 \ge 2.$$

### Lời giải

**Cách 1 (Biến đổi tương đương).**
Bất đẳng thức tương đương với:
$$(x^2 + y^2)(x + y)^2 + (xy + 1)^2 \ge 2(x + y)^2$$
$$\iff \left[(x + y)^2 - 2xy\right](x + y)^2 - 2(x + y)^2 + (xy + 1)^2 \ge 0$$
$$\iff (x + y)^4 - 2(x + y)^2(1 + xy) + (1 + xy)^2 \ge 0 \iff \left[(x + y)^2 - (1 + xy)\right]^2 \ge 0 \quad (\text{luôn đúng}).$$

**Cách 2 (Biến đổi tương đương thành bình phương).**
$$x^2 + y^2 + \left(\frac{xy + 1}{x + y}\right)^2 - 2 \ge 0 \iff (x + y)^2 - 2(xy + 1) + \left(\frac{xy + 1}{x + y}\right)^2 \ge 0$$
$$\iff (x + y)^2 - 2(x + y)\frac{xy + 1}{x + y} + \left(\frac{xy + 1}{x + y}\right)^2 \ge 0 \iff \left(x + y - \frac{xy + 1}{x + y}\right)^2 \ge 0 \quad (\text{luôn đúng}).$$

**Cách 3 (Phương pháp đổi biến).**
Đặt $z = -\dfrac{xy + 1}{x + y} \Rightarrow xz + yz = -xy - 1 \Rightarrow xy + yz + zx = -1$. Bất đẳng thức trở thành $x^2 + y^2 + z^2 \ge 2$. Ta có:
$$x^2 + y^2 + z^2 = (x + y + z)^2 - 2(xy + yz + zx) = (x + y + z)^2 + 2 \ge 2.$$

**Cách 4 (Sử dụng bất đẳng thức Cauchy).**
Bất đẳng thức tương đương $(x + y)^2 + \dfrac{(xy + 1)^2}{(x + y)^2} \ge 2(xy + 1)$. Áp dụng BĐT Cauchy:
$$(x + y)^2 + \frac{(xy + 1)^2}{(x + y)^2} \ge 2\sqrt{(x + y)^2 \cdot \frac{(xy + 1)^2}{(x + y)^2} } = 2|xy + 1| \ge 2(xy + 1).$$

**Cách 5 (Đặt ẩn phụ).**
Đặt $u = x + y,\ v = xy$. Bất đẳng thức trở thành:
$$u^2 - 2v + \left(\frac{1 + v}{u}\right)^2 \ge 2 \iff u^4 - 2u^2(v + 1) + (1 + v)^2 \ge 0 \iff (u^2 - v - 1)^2 \ge 0 \quad (\text{luôn đúng}).$$

— *Trần Văn Hạnh (GV Trường ĐH Phạm Văn Đồng, Quảng Ngãi)*

*Nhận xét:* Kỳ này các bạn Đặng Sỹ Phước Đức (9A1, THCS Lê Văn Thiêm, Hà Tĩnh) và Nguyễn Hùng Cường (An Nhơn, Bình Định) cũng đóng góp các cách giải tương tự. — **Lê Mai (Hà Nội)**

## BÀI TOÁN 93 *(Đề ra)*

*Mời các bạn gửi lời giải về Tòa soạn trước ngày 28/2/2025.*

**Bài toán 93.** Cho hình hộp $ABCD.A'B'C'D'$. Gọi $M, N$ lần lượt là trung điểm của $CD$ và $DD'$; $G, G'$ lần lượt là trọng tâm của các tứ diện $A'D'MN$ và $BCC'D'$. Chứng minh rằng $GG'$ song song với mặt phẳng $(ABB'A')$.
— *Trần Đức Phương (GV THPT Giao Thủy, Nam Định)*

## BẠN CÓ BIẾT? — SỐ NGUYÊN TỐ LỚN NHẤT

Số nguyên tố lớn nhất được biết đến tính đến tháng 10/2024 là số nguyên tố Mersenne $M_{136279841} = 2^{136{.}279{.}841} - 1$, gồm $41{.}024{.}320$ chữ số thập phân, được tìm thấy ngày 12/10/2024 trên hệ thống đám mây do Luke Durant đóng góp cho dự án Great Internet Mersenne Prime Search (GIMPS). Trước đó, kỷ lục thuộc về $M_{82589933}$ ($24{.}862{.}048$ chữ số), giữ kỷ lục gần $6$ năm. Mười tám số nguyên tố kỷ lục gần nhất đều là số nguyên tố Mersenne, có dạng nhị phân gồm toàn chữ số $1$. *(Theo Wikipedia)*
