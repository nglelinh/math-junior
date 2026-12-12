---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Giải bài toán 48, Đề bài toán 50 & Giải đáp đố vui"
slug: "11-nhieu-cach-giai-cho-mot-bai-toan-48"
section: "Nhiều cách giải cho một bài toán"
author: "Dương Văn Sơn, Lê Mai, Trương Quang An & Vân Khanh"
issue: 527
month: 5
year: 2021
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/527/11-nhieu-cach-giai-cho-mot-bai-toan-48/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Giải Bài toán 48

**Bài toán 48.** *Cho ba số thực không âm $x, y, z$ thỏa mãn $x + y + z = 1$. Chứng minh rằng*
$$\frac{1}{1 + x} + \frac{1}{1 + y} + \frac{1}{1 + z} \le \frac{5}{2}.$$

Khi gặp bài toán này thì định hướng đầu tiên ta có thể nghĩ đến là biến đổi tương đương để khử mẫu số, từ đó ta có lời giải sau.

**Lời giải 1.** BĐT cần chứng minh tương đương với:
$$2\left[(1 + y)(1 + z) + (1 + z)(1 + x) + (1 + x)(1 + y)\right] \le 5(1 + x)(1 + y)(1 + z)$$
$$\Leftrightarrow 2(xy + yz + zx + 2x + 2y + 2z + 3) \le 5(xyz + xy + yz + zx + x + y + z + 1)$$
$$\Leftrightarrow 2(xy + yz + zx + 5) \le 5(xyz + xy + yz + zx + 2) \quad (\text{vì } x + y + z = 1)$$
$$\Leftrightarrow 5xyz + 3xy + 3yz + 3zx \ge 0 \quad (1).$$
Vì $x, y, z$ là ba số thực không âm nên bất đẳng thức (1) luôn đúng.

Ta cũng có thể nghĩ đến việc giữ nguyên một biểu thức và thực hiện phép cộng hai biểu thức còn lại ở vế trái bất đẳng thức cần chứng minh, từ đó ta có lời giải sau:

**Lời giải 2.** Ta có:
$$\frac{1}{1 + x} + \frac{1}{1 + y} + \frac{1}{1 + z} = \frac{1}{1 + x} + \frac{y + z + 2}{yz + y + z + 1} \le \frac{1}{1 + x} + \frac{y + z + 2}{y + z + 1} \quad (\text{vì } yz \ge 0)$$
$$= \frac{1}{1 + x} + 1 + \frac{1}{y + z + 1} = 1 + \frac{1}{1 + x} + \frac{1}{2 - x} = 1 + \frac{3}{2 + x(1 - x)} \le \frac{5}{2}$$
(vì từ giả thiết suy ra $0 \le x \le 1 \Rightarrow x(1 - x) \ge 0$).

Ta sẽ sử dụng bất đẳng thức Schwarz để giải bài toán này. Muốn vậy phải biến đổi phù hợp vế trái của bất đẳng thức ở đề bài rồi mới áp dụng, ta có lời giải sau:

**Lời giải 3.** BĐT cần chứng minh tương đương với:
$$\frac{x}{1 + x} + \frac{y}{1 + y} + \frac{z}{1 + z} \ge \frac{1}{2} \quad (2).$$
Áp dụng bất đẳng thức Schwarz, ta có:
$$\frac{x}{1 + x} + \frac{y}{1 + y} + \frac{z}{1 + z} = \frac{x^2}{x^2 + x} + \frac{y^2}{y^2 + y} + \frac{z^2}{z^2 + z} \ge \frac{(x + y + z)^2}{x^2 + x + y^2 + y + z^2 + z}$$
$$\Rightarrow \frac{x}{1 + x} + \frac{y}{1 + y} + \frac{z}{1 + z} \ge \frac{1}{x^2 + y^2 + z^2 + 1} \ge \frac{1}{2} \quad (3)$$
(vì từ giả thiết suy ra $0 \le x, y, z \le 1 \Rightarrow x(1 - x) + y(1 - y) + z(1 - z) \ge 0 \Rightarrow x^2 + y^2 + z^2 \le 1$). Từ (3) suy ra bất đẳng thức (2) đúng.

Đơn giản mẫu số của các thừa số ở vế trái bất đẳng thức cần chứng minh, sau đó đặt ẩn phụ, ta có lời giải sau:

**Lời giải 4.** Đặt $a = x + 1,\ b = y + 1,\ c = z + 1$. Ta có $a \ge 1,\ b \ge 1,\ c \ge 1$ thỏa mãn $a + b + c = 4$ và bất đẳng thức cần chứng minh trở thành:
$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} \le \frac{5}{2} \Leftrightarrow 2(ab + bc + ca) \le 5abc \quad (4).$$
Mặt khác, ta có $a \ge 1,\ b \ge 1,\ c \ge 1$ thỏa mãn $a + b + c = 4$ suy ra:
$$(a - 1)(b - 1)(c - 1) \ge 0 \Rightarrow abc - ab - bc - ca + a + b + c - 1 \ge 0 \Rightarrow abc - ab - bc - ca + 3 \ge 0$$
$$\Rightarrow 5abc \ge 2(ab + bc + ca) + 3(ab + bc + ca - 5) \quad (5)$$
và $(a - 1)(b - 1) + (b - 1)(c - 1) + (c - 1)(a - 1) \ge 0 \Rightarrow ab + bc + ca - 2(a + b + c) + 3 \ge 0 \Rightarrow ab + bc + ca \ge 5$ (6).

Từ (5) và (6) suy ra bất đẳng thức (4) đúng.

*DƯƠNG VĂN SƠN (GV THPT Kim Liên, huyện Nam Đàn, tỉnh Nghệ An)*

*Nhận xét.* Bạn Nguyễn Hùng Cường (Bình Định) và bạn Đào Quang Anh (Hà Nội) cũng đưa ra một số cách giải tương tự. — *LÊ MAI (Hà Nội)*

## Đề bài mới — Bài toán 50

Mời các bạn gửi lời giải Bài toán 50 dưới đây về Tòa soạn Tạp chí TH&TT trước ngày 30.6.2021.

**Bài toán 50.** *Trong hình vuông $ABCD$ vẽ nửa đường tròn đường kính $AD$ và cung $AC$ với tâm là $D$. Nối $D$ với điểm $P$ bất kỳ trên cung $AC$, $DP$ cắt nửa đường tròn đường kính $AD$ ở $K$. Chứng minh $PK$ bằng khoảng cách từ $P$ đến $AB$.*

*TRƯƠNG QUANG AN (Xã Nghĩa Thắng, huyện Tư Nghĩa, tỉnh Quảng Ngãi)*

## Giải đáp Đố vui: 7 số có tổng bằng 2828

*(Đề đăng trên THTT số 517 tháng 7 năm 2020)*

**Đề bài.** *Bạn hãy điền $7$ số nguyên liên tiếp với tổng bằng $2828$ vào Hình 1 sao cho mỗi số nằm trong một hình tròn và các tổng ba số thẳng hàng đều bằng nhau. Biết rằng số nhỏ nhất nằm bên trong tam giác.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-11-1.svg' | relative_url }}" alt="Hình 1 — Đề bài 7 số có tổng bằng 2828">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Gọi $x + 1$ là số nguyên nhỏ nhất trong $7$ số nguyên liên tiếp. Xét tổng $7$ số đó:
$$(x + 1) + (x + 2) + \dots + (x + 7) = 7x + 1 + 2 + \dots + 7 = 7x + 28 = 2828,$$
suy ra $x = 400$. Ta chuyển về xét bài toán đơn giản hơn khi trừ đi $x = 400$ trong mỗi hình tròn: điền $7$ số nguyên liên tiếp từ $1$ đến $7$ vào Hình 1 sao cho các tổng ba số thẳng hàng đều bằng nhau. Tổng $7$ số nguyên liên tiếp từ $1$ đến $7$ là $28$. Gọi tổng ba số thẳng hàng là $s$. Đặt $7$ số trong các hình tròn là $a, b, c, d, e, g, h$ như ở Hình 2.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-11-2.svg' | relative_url }}" alt="Hình 2 — Đặt ẩn a, b, c, d, e, g, h">
  <figcaption>Hình 2</figcaption>
</figure>

Theo giả thiết có các đẳng thức sau:
$$a + b + e = a + c + g = a + d + h = b + c + d = e + g + h = s.$$
Cộng ba tổng đầu tiên trong các đẳng thức nêu trên và sử dụng các đẳng thức nêu trên ta được:
$$a + b + e + a + c + g + a + d + h = 3s = 2a + 28 = 3a + 2s.$$
Từ đó $s = 3a$ và $a + 2s = 28$, suy ra $a + 6a = 28$, dẫn đến $a = 4$ và $s = 12$. Thay $a = 4$ vào các đẳng thức trên với số nhỏ nhất bằng $1$ nằm bên trong tam giác ta tìm được nghiệm như ở Hình 3.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/527/figures/fig-11-3.svg' | relative_url }}" alt="Hình 3 — Nghiệm của bài toán rút gọn (1 đến 7)">
  <figcaption>Hình 3</figcaption>
</figure>

Cộng thêm $x = 400$ vào mỗi số vừa tìm ra thì được một nghiệm của bài toán. Đổi chỗ cặp số $(405; 403)$ và cặp số $(406; 402)$ ta được nghiệm thứ hai. Bài toán có $2$ nghiệm.

*Hoan nghênh bạn Phan Thế Anh (Hà Nam) có lời giải đầy đủ; các bạn Nguyễn Ngọc Diệp (Điện Biên), Trần Đại Bảo Khanh (Thừa Thiên Huế) tìm ra một nghiệm.* — *VÂN KHANH (Hà Nội)*
